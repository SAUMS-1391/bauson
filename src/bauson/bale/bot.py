import asyncio
from typing import Union, List, Any
import httpx
import json
import inspect
import secrets
import time
import os
import re
import logging
import ipaddress
import socket
import math
import functools
from time import monotonic
from collections import deque
from urllib.parse import urlsplit, unquote, quote
from contextvars import ContextVar
from .models import (Update, LabeledPrice, ChatFullInfo, File, InputMediaPhoto, InputSticker,
                     MessageResponse, GetMeResponse, BotName, BotDescription, BotShortDescription, ChatAdministratorsResponse, ChatMember, EditedMessage,
                     WebhookInfo, SendMediaResult, SendMediaGroupResult, ApiResponse)
from .keyboards import Keyboard, InLine
from ..limiter import Limiter

from .enums import ActionsEnum, Types
from ..errors import format_error, MediaError


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.propagate = False
if not logger.handlers:
    logger.addHandler(logging.StreamHandler())
for _handler in logger.handlers:
    _handler.setLevel(logging.INFO)
    _handler.setFormatter(logging.Formatter('%(message)s'))


def _log(level, message, *args):
    logger.log(level, message, *args)

try:
    import psutil
except ImportError:
    psutil = None


class BotClient:
    __slots__ = ('token', 'base_url', 'offset', 'handler',
                 'session', 'use_webhook', '_bot_username',
                 '_current_message', '_queues', '_workers',
                 'download_base_url',
                 'global_queue', 'user_queue_maxsize', 'limiter', '_stop_event',
                 '_pending_updates', '_pending_count', '_pending_limit', '_pending_condition',
                 '_poll_task', '_worker_task', 'request_timeout', 'parse_mode',
                 '_webhook_server', '_debug_enabled', '_debug_updates',
                 '_debug_errors', '_debug_total_ms', '_debug_max_ms',
                 '_debug_handler_total_ms', '_debug_handler_max_ms', '_debug_handler_count',
                 '_debug_last_cpu_time', '_debug_last_wall_time',
                 '_debug_process', '_input_waiters', '_input_backlog',
                 '_input_consumed_updates')

    def __init__(self, token: str, use_webhook: bool = False,
                 global_queue_maxsize: int = 5000, user_queue_maxsize: int = 20,
                 limit: int = 20, limit_rate: int = 20,
                 base_url: str = 'https://tapi.bale.ai',
                 request_timeout: float = 30.0, parse_mode: str = None):

        if not isinstance(token, str) or not token.strip():
            raise ValueError('Bot token must be a non-empty string.')
        if 'token' in token.lower():
            _log(logging.ERROR, "❌ Invalid bot token: you passed the placeholder word 'token' instead of a real bot token.")
            raise SystemExit(1)
        if not isinstance(base_url, str) or not base_url.startswith(('https://', 'http://')):
            raise ValueError('base_url must be a valid HTTP(S) URL.')
        if request_timeout <= 0:
            raise ValueError('request_timeout must be greater than zero.')
        if global_queue_maxsize <= 0 or user_queue_maxsize <= 0:
            raise ValueError('Queue sizes must be greater than zero.')

        self.token = token.strip()
        self.base_url = f'{base_url.rstrip("/")}/bot{self.token}'
        self.request_timeout = request_timeout
        self.parse_mode = parse_mode
        self.offset = None
        self.handler = []
        self.session = httpx.AsyncClient(timeout=request_timeout)
        self.use_webhook = use_webhook
        self._bot_username = None
        self._current_message = ContextVar('current_message', default=None)
        self._queues = {}
        self._workers = {}
        self.download_base_url = f'{base_url.rstrip("/")}/file/bot{self.token}/'
        self.global_queue = asyncio.Queue(maxsize=global_queue_maxsize)
        self.user_queue_maxsize = user_queue_maxsize
        self._pending_updates = {}
        self._pending_count = 0
        self._pending_limit = global_queue_maxsize
        self._pending_condition = asyncio.Condition()

        self.limiter = Limiter(limit=limit, rate=limit_rate)
        self._stop_event = asyncio.Event()
        self._poll_task = None
        self._worker_task = None
        self._webhook_server = None
        self._debug_enabled = False
        self._debug_updates = 0
        self._debug_errors = 0
        self._debug_total_ms = 0.0
        self._debug_max_ms = 0.0
        self._debug_handler_total_ms = 0.0
        self._debug_handler_max_ms = 0.0
        self._debug_handler_count = 0
        self._debug_last_cpu_time = 0.0
        self._debug_last_wall_time = 0.0
        self._debug_process = None
        self._input_waiters = {}
        self._input_backlog = {}
        self._input_consumed_updates = set()

    def _ensure_session(self):
        if self.session.is_closed:
            self.session = httpx.AsyncClient(timeout=self.request_timeout)

    async def __aenter__(self):
        self._ensure_session()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await self.close()

    def _resolve_chat_id(self, chat_id=None):
        if chat_id is not None:
            return chat_id

        current = self._current_message.get()
        if current is None or current.get('chat_id') is None:
            raise RuntimeError(
                'chat_id is required when this method is called outside an update handler.'
            )
        return current['chat_id']

    def on_limit(
        self,
        time: float = 60,
        count: int = 5,
        delete_message: bool = False,
        text: str = "❌ تا {rest_time} ثانیه دیگه صبر کن..."
    ):
        if isinstance(count, bool) or not isinstance(count, int) or count <= 0:
            raise ValueError("count must be a positive integer.")
        if (isinstance(time, bool) or not isinstance(time, (int, float))
                or not math.isfinite(time) or time <= 0):
            raise ValueError("time must be a finite positive number.")
        if not isinstance(delete_message, bool):
            raise TypeError("delete_message must be a bool.")
        if not isinstance(text, str):
            raise TypeError("text must be a string.")

        def decorator(func):
            if not callable(func):
                raise TypeError("Handler must be callable.")

            buckets: dict = {}
            warned: set = set()
            lock = asyncio.Lock()

            @functools.wraps(func)
            async def wrapper(update):
                user_id = update.user_id
                if user_id is None:
                    result = func(update)
                    return await result if inspect.isawaitable(result) else result

                now = monotonic()
                cutoff = now - time
                exceeded = False
                rest_time = 0.0
                first_warning = False

                async with lock:
                    q = buckets.setdefault(user_id, deque())
                    while q and q[0] <= cutoff:
                        q.popleft()

                    if len(q) >= count:
                        exceeded = True
                        rest_time = q[0] + time - now
                        if user_id not in warned:
                            warned.add(user_id)
                            first_warning = True
                    else:
                        q.append(now)
                        warned.discard(user_id)

                if not exceeded:
                    result = func(update)
                    return await result if inspect.isawaitable(result) else result

                if first_warning:
                    try:
                        display = max(1, math.ceil(rest_time))
                        formatted = text.replace("{rest_time}", str(display))
                        await update._bot.send_message(formatted, chat_id=update.chat_id)
                    except Exception as exc:
                        _log(logging.WARNING, format_error("Rate Limit Reply Error", exc))

                if delete_message and update.message_id is not None:
                    try:
                        await update._bot.delete_message(
                            message_id=update.message_id,
                            chat_id=update.chat_id,
                        )
                    except Exception as exc:
                        _log(logging.WARNING, format_error("Rate Limit Delete Error", exc))

                return None

            return wrapper

        return decorator

    def on_update(self, *filter_func):
        for item in filter_func:
            if not callable(item):
                raise TypeError('Every update filter must be callable.')

        def decorator(user_function):
            if not callable(user_function):
                raise TypeError('Update handler must be callable.')
            self.handler.append({'func': user_function, 'filter': tuple(filter_func)})
            return user_function
        return decorator

    @staticmethod
    def _input_value(update, expected_type):
        return {
            'text': update.text,
            'image': update.photo,
            'document': update.document,
            'video': update.video,
        }.get(expected_type)

    def _remember_input_candidate(self, update):
        if update.chat_id is None or update.user_id is None:
            return
        if not any((update.text is not None, update.photo is not None,
                    update.document is not None, update.video is not None)):
            return
        key = (str(update.chat_id), str(update.user_id))
        self._input_backlog.setdefault(key, deque()).append(update)

    def _remove_input_candidate(self, update):
        if update.chat_id is None or update.user_id is None:
            return
        key = (str(update.chat_id), str(update.user_id))
        backlog = self._input_backlog.get(key)
        if not backlog:
            return
        try:
            backlog.remove(update)
        except ValueError:
            pass
        if not backlog:
            self._input_backlog.pop(key, None)

    def _take_queued_input_candidate(self, key, expected_type, current_update):
        backlog = self._input_backlog.get(key)
        if not backlog:
            return None
        for candidate in tuple(backlog):

            if candidate is current_update:
                continue
            value = self._input_value(candidate, expected_type)
            if value is not None:
                backlog.remove(candidate)
                self._input_consumed_updates.add(id(candidate))
                if not backlog:
                    self._input_backlog.pop(key, None)
                return value
        return None

    async def input(self, text: str, chat_id=None, wait_for=None, time_out=10, type='text'):

        if not isinstance(text, str):
            raise TypeError('text must be a string.')
        if type == 'photo':
            type = 'image'
        if type not in ('text', 'image', 'document', 'video'):
            raise ValueError("type must be 'text', 'image' (or 'photo'), 'document', or 'video'.")
        if time_out is not None and (
            isinstance(time_out, bool) or not isinstance(time_out, (int, float))
            or not math.isfinite(time_out) or time_out < 0
        ):
            raise ValueError('time_out must be a finite non-negative number or None.')

        current = self._current_message.get()
        destination = self._resolve_chat_id(chat_id)
        response_chat = wait_for
        if response_chat is None:
            if current is None or current.get('chat_id') is None:
                raise RuntimeError(
                    'wait_for is required when input() is called outside an update handler.'
                )
            response_chat = current['chat_id']

        sender_id = current.get('user_id') if current is not None else None
        if sender_id is None:
            raise RuntimeError(
                'input() must be called from an update handler with a known user ID.'
            )
        key = (str(response_chat), str(sender_id))
        future = asyncio.get_running_loop().create_future()
        future.expected_type = type
        self._input_waiters.setdefault(key, []).append(future)
        current_update = current.get('_update') if current is not None else None
        queued_value = self._take_queued_input_candidate(
            key, type, current_update
        )
        if queued_value is not None:
            future.set_result(queued_value)

        try:


            if text and not future.done():
                await self.send_message(text, chat_id=destination)
            try:
                if time_out is None:
                    return await future
                return await asyncio.wait_for(future, timeout=time_out)
            except asyncio.TimeoutError:

                return None
        finally:
            waiters = self._input_waiters.get(key)
            if waiters is not None:
                try:
                    waiters.remove(future)
                except ValueError:
                    pass
                if not waiters:
                    self._input_waiters.pop(key, None)
            if not future.done():
                future.cancel()

    def _deliver_input_response(self, update):
        if update.chat_id is None:
            return False

        chat_key = str(update.chat_id)
        sender_key = str(update.user_id) if update.user_id is not None else None
        if sender_key is None:
            return False
        key = (chat_key, sender_key)
        waiters = self._input_waiters.get(key)
        if not waiters:
            return False

        for future in tuple(waiters):
            if future.done():
                waiters.remove(future)
                continue

            response = self._input_value(update, future.expected_type)

            if response is not None:
                waiters.remove(future)
                future.set_result(response)
                if not waiters:
                    self._input_waiters.pop(key, None)
                return True

        if not waiters:
            self._input_waiters.pop(key, None)
        return False

    async def _post(self, url, *args, **kwargs):
        self._ensure_session()
        data = kwargs.get('data')
        if isinstance(data, dict):
            clean = {}
            for key, value in data.items():
                if value is None:
                    continue
                if hasattr(value, 'to_dict'):
                    value = json.dumps(value.to_dict(), ensure_ascii=False)
                elif isinstance(value, (dict, list, tuple)):
                    value = json.dumps(value, ensure_ascii=False)
                clean[key] = value
            kwargs['data'] = clean

        from ..errors import (
            APIError, InvalidTokenError, InvalidRequestError,
            NetworkError, RateLimitError, redact_secrets
        )

        for attempt in range(4):
            self._ensure_session()
            multipart_files = kwargs.get('files')
            if isinstance(multipart_files, dict):
                for file_value in multipart_files.values():
                    if isinstance(file_value, tuple) and len(file_value) > 1:
                        stream = file_value[1]
                        if hasattr(stream, 'seek'):
                            stream.seek(0)
            try:
                response = await self.session.post(url, *args, **kwargs)
            except (httpx.ConnectError, httpx.ConnectTimeout) as exc:
                if attempt < 3:
                    await asyncio.sleep(min(2 ** attempt, 8))
                    await self.limiter.acquire()
                    continue
                raise NetworkError(redact_secrets(str(exc))) from None
            except httpx.HTTPError as exc:
                raise NetworkError(redact_secrets(str(exc))) from None
            except RuntimeError as exc:
                if self.session.is_closed and attempt < 3:
                    self._ensure_session()
                    continue
                raise NetworkError(redact_secrets(str(exc))) from None

            try:
                payload = response.json()
            except ValueError:
                payload = None

            if isinstance(payload, dict) and payload.get('ok') in (False, 0):
                error_code = payload.get('error_code')
                description = payload.get('description', 'Bale API request failed.')
                if error_code == 429:
                    if attempt < 3:
                        parameters = payload.get('parameters') or {}
                        retry_after = parameters.get('retry_after')
                        if retry_after is None:
                            retry_after = min(2 ** attempt, 30)
                        try:
                            retry_after = max(0.0, float(retry_after))
                        except (TypeError, ValueError):
                            retry_after = min(2 ** attempt, 30)
                        await asyncio.sleep(retry_after)
                        await self.limiter.acquire()
                        continue
                    raise RateLimitError(
                        description, error_code=error_code, payload=payload
                    )
                error_type = (
                    InvalidTokenError if error_code == 401 else
                    InvalidRequestError if isinstance(error_code, int) and 400 <= error_code < 500 else
                    APIError
                )
                raise error_type(description, error_code=error_code, payload=payload)

            try:
                response.raise_for_status()
            except httpx.HTTPError as exc:
                raise NetworkError(redact_secrets(str(exc))) from None
            except RuntimeError as exc:
                if self.session.is_closed and attempt < 3:
                    self._ensure_session()
                    continue
                raise NetworkError(redact_secrets(str(exc))) from None

            return response

        raise RateLimitError('Bale API rate limit exceeded after retries.', error_code=429)

    async def _post_local_file(self, endpoint, data, field, file_path):
        from pathlib import Path

        path = Path(file_path)
        try:
            file_obj = await asyncio.to_thread(path.open, 'rb')
        except FileNotFoundError as exc:
            raise FileNotFoundError(f'Local media file not found: {file_path}') from exc

        try:
            await self.limiter.acquire()
            upload_data = dict(data)
            upload_data.pop(field, None)
            return await self._post(
                f'{self.base_url}/{endpoint}',
                data=upload_data,
                files={field: (path.name, file_obj)}
            )
        finally:
            file_obj.close()

    async def get_updates(self, offset: int = None, limit: int = None, timeout: int = None, request_timeout: int = None
                          ) -> dict[str, Any]:
        payload = {}
        if timeout is not None and (
            isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 0
        ):
            raise ValueError('timeout must be a non-negative integer.')
        if limit is not None and (
            isinstance(limit, bool) or not isinstance(limit, int) or limit <= 0
        ):
            raise ValueError('limit must be a positive integer.')
        if request_timeout is not None and request_timeout <= 0:
            raise ValueError('request_timeout must be greater than zero.')

        if offset is not None:
            payload["offset"] = offset

        if limit is not None:
            payload["limit"] = limit

        if timeout is not None:
            payload["timeout"] = timeout

        await self.limiter.acquire()

        response = await self._post(
            f"{self.base_url}/getUpdates",
            json=payload, timeout=request_timeout
        )
        return response.json()

    async def send_message(self, text: str, chat_id: Union[str, int]=None, markup: Union[InLine, Keyboard]=None, reply_to_message_id: int=None, reply_markup=None, message_thread_id: int=None) -> MessageResponse:
        if not isinstance(text, str) or not text:
            raise ValueError('text must be a non-empty string.')
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'text': text
        }
        if self.parse_mode is not None:
            data['parse_mode'] = self.parse_mode
        markup = reply_markup if reply_markup is not None else markup
        if markup:
            data['reply_markup'] = markup
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id

        if reply_to_message_id is not None:
            data["reply_to_message_id"] = reply_to_message_id

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/sendMessage', data=data)

        return MessageResponse(response.json())

    async def get_me(self) -> GetMeResponse:

        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/getMe')
        return GetMeResponse(response.json())

    async def set_settings(self, can_join_groups: bool = None,
                           has_topics_enabled: bool = None,
                           allows_users_to_create_topics: bool = None) -> ApiResponse:

        values = {
            'can_join_groups': can_join_groups,
            'has_topics_enabled': has_topics_enabled,
            'allows_users_to_create_topics': allows_users_to_create_topics,
        }
        if all(value is None for value in values.values()):
            raise ValueError('At least one setting must be provided.')
        if any(value is not None and not isinstance(value, bool) for value in values.values()):
            raise TypeError('Bot settings must be bool or None.')
        data = {key: value for key, value in values.items() if value is not None}
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/setMySettings', data=data)
        return ApiResponse(response.json())

    async def set_name(self, name: str) -> ApiResponse:
        if not isinstance(name, str) or not 1 <= len(name) <= 64:
            raise ValueError('name must be a string between 1 and 64 characters.')
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/setMyName', data={'name': name})
        return ApiResponse(response.json())

    async def get_name(self) -> BotName:
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/getMyName')
        return BotName(response.json())

    async def set_welcome_description(self, description: str = '') -> ApiResponse:
        if not isinstance(description, str) or len(description) > 512:
            raise ValueError('description must be a string of at most 512 characters.')
        await self.limiter.acquire()
        response = await self._post(
            f'{self.base_url}/setMyDescription', data={'description': description})
        return ApiResponse(response.json())

    async def get_welcome_description(self) -> BotDescription:
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/getMyDescription')
        return BotDescription(response.json())

    async def get_description(self) -> BotShortDescription:
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/getMyShortDescription')
        return BotShortDescription(response.json())

    async def set_description(self, short_description: str = '') -> ApiResponse:
        if not isinstance(short_description, str) or len(short_description) > 255:
            raise ValueError('short_description must be a string of at most 255 characters.')
        await self.limiter.acquire()
        response = await self._post(
            f'{self.base_url}/setMyShortDescription',
            data={'short_description': short_description})
        return ApiResponse(response.json())

    async def get_short_description(self) -> BotShortDescription:
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/getMyShortDescription')
        return BotShortDescription(response.json())

    async def set_profile(self, photo: str = None, is_local_file: bool = True, *, file=None) -> ApiResponse:

        if photo is None:
            photo = file
        if photo is None:
            raise ValueError('photo is required.')
        if hasattr(photo, 'value'):
            photo = photo.value
        from pathlib import Path
        path = Path(photo)
        if not path.is_file():
            raise FileNotFoundError(f'Profile photo file not found: {photo}')
        try:
            file_obj = await asyncio.to_thread(path.open, 'rb')
        except OSError:
            raise
        try:
            await self.limiter.acquire()
            response = await self._post(
                f'{self.base_url}/setMyProfilePhoto',
                data={'photo': {'type': 'static', 'photo': 'attach://avatar'}},
                files={'avatar': (path.name, file_obj)}
            )
        finally:
            file_obj.close()
        return ApiResponse(response.json())

    async def remove_profile(self) -> ApiResponse:
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/removeMyProfilePhoto')
        return ApiResponse(response.json())

    async def get_profile(self) -> GetMeResponse:

        return await self.get_me()

    async def set_webhook(self, url: str) -> ApiResponse:
        parsed_url = urlsplit(url) if isinstance(url, str) else None
        if parsed_url is None or parsed_url.scheme != 'https' or not parsed_url.netloc:
            raise ValueError('url must be an absolute HTTPS URL.')
        data = {'url': url}

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/setWebhook', data=data)

        return ApiResponse(response.json())

    async def delete_webhook(self) -> ApiResponse:

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/deleteWebhook')

        return ApiResponse(response.json())

    async def get_webhook_info(self) -> WebhookInfo:

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/getWebhookInfo')

        return WebhookInfo(response.json())

    async def forward_message(self, from_chat_id: Union[str, int], message_id: int, chat_id: Union[str, int]=None, message_thread_id: int=None) -> MessageResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'from_chat_id': from_chat_id,
            'message_id': message_id
        }
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id
        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/forwardMessage', data=data)
        return MessageResponse(response.json())

    async def copy_message(self, from_chat_id: Union[str, int], message_id: int, chat_id: Union[str, int]=None, reply_markup=None, message_thread_id: int=None) -> MessageResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'from_chat_id': from_chat_id,
            'message_id': message_id
        }
        if reply_markup is not None:
            data['reply_markup'] = reply_markup
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id

        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/copyMessage', data=data)
        return MessageResponse(response.json())

    async def reply(self, text: str, markup: Union[Keyboard, InLine] = None, reply_markup=None) -> Union[MessageResponse, None]:
        if not isinstance(text, str) or not text:
            raise ValueError('text must be a non-empty string.')
        markup = reply_markup if reply_markup is not None else markup
        message = self._current_message.get()

        if message is None:
            return None

        data = {
            'chat_id': message['chat_id'],
            'text': text,
            'reply_to_message_id': message['message_id']
        }
        if markup:
            data['reply_markup'] = markup
        if self.parse_mode is not None:
            data['parse_mode'] = self.parse_mode

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/sendMessage', data=data)

        return MessageResponse(response.json())

    async def send_photo(self, file: str=None, chat_id: Union[str, int]=None, from_chat_id: Union[str, int]=None, caption: str=None, reply_to_message_id: int=None, markup: Union[InLine, Keyboard]=None, is_local_file: bool=False, message_thread_id: int=None, *, photo=None) -> SendMediaResult:
        chat_id = self._resolve_chat_id(chat_id)
        if file is None:
            file = photo
        if hasattr(file, 'value'):
            is_local_file = getattr(file, 'kind', None) == 'path'
            file = file.value
        data = {'chat_id': chat_id, 'caption': caption}
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id
        if from_chat_id:
            data['from_chat_id'] = from_chat_id
        if reply_to_message_id:
            data['reply_to_message_id'] = reply_to_message_id
        if markup:
            data['reply_markup'] = markup

        if not is_local_file:
            data['photo'] = file
            await self.limiter.acquire()
            response = await self._post(f'{self.base_url}/sendPhoto', data=data)

            data_json = response.json()
            return SendMediaResult(data_json)

        else:
            response = await self._post_local_file('sendPhoto', data, 'photo', file)
            return SendMediaResult(response.json())

    async def send_audio(self, file: str=None, chat_id: Union[str, int]=None, caption: str=None, reply_to_message_id: int=None, markup: Union[InLine, Keyboard]=None, is_local_file: bool=False, message_thread_id: int=None, *, audio=None) -> SendMediaResult:
        chat_id = self._resolve_chat_id(chat_id)
        if file is None:
            file = audio
        if hasattr(file, 'value'):
            is_local_file = getattr(file, 'kind', None) == 'path'
            file = file.value
        data = {'chat_id': chat_id, 'caption': caption}
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id
        if reply_to_message_id is not None:
            data['reply_to_message_id'] = reply_to_message_id
        if markup is not None:
            data['reply_markup'] = markup
        if not is_local_file:
            data['audio'] = file
            await self.limiter.acquire()
            response = await self._post(f'{self.base_url}/sendAudio', data=data)
            return SendMediaResult(response.json())
        response = await self._post_local_file('sendAudio', data, 'audio', file)
        return SendMediaResult(response.json())

    async def send_document(self, file: str=None, chat_id: Union[str, int]=None, caption: str=None, reply_to_message_id: int=None, markup: Union[InLine, Keyboard]=None, is_local_file: bool=False, message_thread_id: int=None, *, document=None) -> SendMediaResult:
        chat_id = self._resolve_chat_id(chat_id)
        if file is None:
            file = document
        if hasattr(file, 'value'):
            is_local_file = getattr(file, 'kind', None) == 'path'
            file = file.value

        data = {'chat_id': chat_id, 'caption': caption}
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id
        if reply_to_message_id:
            data['reply_to_message_id'] = reply_to_message_id
        if markup:
            data['reply_markup'] = markup

        if not is_local_file:

            data['document'] = file

            await self.limiter.acquire()

            response = await self._post(f'{self.base_url}/sendDocument', data=data)

            return SendMediaResult(response.json())

        else:
            response = await self._post_local_file('sendDocument', data, 'document', file)
            return SendMediaResult(response.json())

    async def send_video(self, file: str=None, chat_id: Union[str, int]=None, caption: str=None, reply_to_message_id: int=None, markup: Union[InLine, Keyboard]=None, is_local_file: bool=False, message_thread_id: int=None, *, video=None) -> SendMediaResult:
        chat_id = self._resolve_chat_id(chat_id)
        if file is None:
            file = video
        if hasattr(file, 'value'):
            is_local_file = getattr(file, 'kind', None) == 'path'
            file = file.value
        data = {'chat_id': chat_id, 'caption': caption}
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id
        if reply_to_message_id:
            data['reply_to_message_id'] = reply_to_message_id
        if markup:
            data['reply_markup'] = markup

        if not is_local_file:

            data['video'] = file

            await self.limiter.acquire()

            response = await self._post(f'{self.base_url}/sendVideo', data=data)

            return SendMediaResult(response.json())

        else:
            response = await self._post_local_file('sendVideo', data, 'video', file)
            return SendMediaResult(response.json())

    async def send_animation(self, file: str=None, chat_id: Union[str, int]=None, caption: str=None, reply_to_message_id: int=None, markup: Union[InLine, Keyboard]=None, is_local_file: bool=False, message_thread_id: int=None, *, animation=None) -> SendMediaResult:
        chat_id = self._resolve_chat_id(chat_id)
        if file is None:
            file = animation
        if hasattr(file, 'value'):
            is_local_file = getattr(file, 'kind', None) == 'path'
            file = file.value
        data = {'chat_id': chat_id, 'caption': caption}
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id
        if reply_to_message_id:
            data['reply_to_message_id'] = reply_to_message_id
        if markup:
            data['reply_markup'] = markup

        if not is_local_file:
            data['animation'] = file
            await self.limiter.acquire()
            response = await self._post(f'{self.base_url}/sendAnimation', data=data)
            return SendMediaResult(response.json())
        else:
            response = await self._post_local_file('sendAnimation', data, 'animation', file)
            return SendMediaResult(response.json())

    async def send_voice(self, file: str=None, chat_id: Union[str, int]=None, caption: str=None, reply_to_message_id: int=None, markup: Union[InLine, Keyboard]=None, is_local_file: bool=False, message_thread_id: int=None, *, voice=None) -> SendMediaResult:
        chat_id = self._resolve_chat_id(chat_id)
        if file is None:
            file = voice
        if hasattr(file, 'value'):
            is_local_file = getattr(file, 'kind', None) == 'path'
            file = file.value

        data = {'chat_id': chat_id}
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id

        if reply_to_message_id:
            data['reply_to_message_id'] = reply_to_message_id

        if markup:
            data['reply_markup'] = markup

        if caption:

            data['caption'] = caption

        if not is_local_file:

            data['voice'] = file

            await self.limiter.acquire()

            response = await self._post(f'{self.base_url}/sendVoice', data=data)

            return SendMediaResult(response.json())

        else:

            response = await self._post_local_file('sendVoice', data, 'voice', file)
            return SendMediaResult(response.json())

    async def send_sticker(
        self,
        sticker: str = None,
        chat_id: Union[str, int] = None,
        reply_to_message_id: int = None,
        message_thread_id: int = None,
        emoji: str = None,
        is_local_file: bool = False,
        *,
        file=None,
    ) -> SendMediaResult:
        chat_id = self._resolve_chat_id(chat_id)
        if sticker is None:
            sticker = file
        if sticker is None:
            raise ValueError('sticker is required.')
        if hasattr(sticker, 'value'):
            is_local_file = getattr(sticker, 'kind', None) == 'path'
            sticker = sticker.value

        data = {'chat_id': chat_id}
        if reply_to_message_id is not None:
            data['reply_to_message_id'] = reply_to_message_id
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id
        if emoji is not None:
            data['emoji'] = emoji

        if is_local_file:
            response = await self._post_local_file('sendSticker', data, 'sticker', sticker)
        else:
            data['sticker'] = sticker
            await self.limiter.acquire()
            response = await self._post(f'{self.base_url}/sendSticker', data=data)
        return SendMediaResult(response.json())

    async def send_media_group(self, media: List[Union[dict, InputMediaPhoto]], chat_id: Union[str, int]=None, reply_to_message_id: int=None) -> SendMediaGroupResult:
        if not isinstance(media, (list, tuple)) or not 2 <= len(media) <= 10:
            raise MediaError('media must contain between 2 and 10 items.')

        chat_id = self._resolve_chat_id(chat_id)
        result = []
        files = {}
        opened_files = []

        try:
            for index, item in enumerate(media, 1):
                if isinstance(item, InputMediaPhoto):
                    media_type = Types.photo
                    media_value = item.media
                    is_local_file = item.is_local_file
                    caption = item.caption
                elif isinstance(item, dict):
                    media_type = item.get('type')
                    media_value = item.get('media')
                    is_local_file = item.get('is_local_file', False)
                    caption = item.get('caption')
                else:
                    raise MediaError(f'Media item {index} must be a dictionary.')

                if not isinstance(media_type, Types):
                    raise MediaError(
                        f'Media item {index} type must be a Types value.'
                    )
                if media_type not in (Types.photo, Types.video):
                    raise MediaError(
                        f'Media item {index} has an unsupported media type.'
                    )
                if not isinstance(media_value, str) or not media_value.strip():
                    raise MediaError(f'Media item {index} requires a non-empty media value.')
                if not isinstance(is_local_file, bool):
                    raise MediaError(f'Media item {index} is_local_file must be a bool.')
                if caption is not None and not isinstance(caption, str):
                    raise MediaError(f'Media item {index} caption must be a string.')

                item_data = {
                    'type': media_type.value,
                    'media': media_value
                }
                if caption is not None:
                    item_data['caption'] = caption

                if is_local_file:
                    from pathlib import Path
                    file_path = Path(media_value)
                    try:
                        file_obj = await asyncio.to_thread(file_path.open, 'rb')
                    except OSError as exc:
                        raise MediaError(
                            f'Cannot open local media file for item {index}: {media_value}'
                        ) from exc
                    opened_files.append(file_obj)
                    file_name = f'file_{index}_{file_path.name}'
                    item_data['media'] = f'attach://{file_name}'
                    files[file_name] = (file_name, file_obj)

                result.append(item_data)

            data = {
                'chat_id': chat_id,
                'media': json.dumps(result, ensure_ascii=False)
            }
            if reply_to_message_id is not None:
                data['reply_to_message_id'] = reply_to_message_id

            await self.limiter.acquire()
            response = await self._post(
                f'{self.base_url}/sendMediaGroup',
                data=data,
                files=files if files else None
            )
            return SendMediaGroupResult(response.json())
        finally:
            for file_obj in opened_files:
                file_obj.close()

    async def send_location(self, latitude: float, longitude: float, chat_id: Union[str, int]=None, horizontal_accuracy: float=None, reply_to_message_id: int=None, markup: Union[InLine, Keyboard]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'latitude': latitude,
            'longitude': longitude,
        }
        if horizontal_accuracy:
            data['horizontal_accuracy'] = horizontal_accuracy
        if reply_to_message_id:
            data['reply_to_message_id'] = reply_to_message_id
        if markup:
            data['reply_markup'] = markup

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/sendLocation', data=data)

        return ApiResponse(response.json())

    async def send_contact(self, phone_number: str, first_name: str, chat_id: Union[str, int]=None, last_name: str=None, reply_to_message_id: int=None, markup: Union[InLine, Keyboard]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'phone_number': phone_number,
            'first_name': first_name
        }
        if last_name:
            data['last_name'] = last_name
        if reply_to_message_id:
            data['reply_to_message_id'] = reply_to_message_id
        if markup:
            data['reply_markup'] = markup

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/sendContact', data=data)

        return ApiResponse(response.json())

    async def send_action(self, action: Union[str, ActionsEnum], chat_id: Union[str, int]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {'chat_id': chat_id}
        if isinstance(action, str):
            data['action'] = action
        else:
            data['action'] = action.value

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/sendChatAction', data=data)

        return ApiResponse(response.json())

    async def get_file(self, file_id: str) -> File:
        data = {'file_id': file_id}

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/getFile', data=data)

        return File(response.json())

    async def answer_callback_query(self, callback_id: str, text: str = None, show_alert: bool = False) -> ApiResponse:

        data = {'callback_query_id': callback_id}

        if text:
            data['text'] = text
        if show_alert:
            data['show_alert'] = show_alert

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/answerCallbackQuery', data=data)

        return ApiResponse(response.json())

    async def ask_review(self, user_id: int, delay: int) -> ApiResponse:

        if not 0 <= delay <= 10:
            raise ValueError(
                "Invalid value in ask_review(): delay must be between 0 and 10 seconds."
            )

        data = {'user_id': user_id, 'delay_seconds': delay}

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/askReview', data=data)

        return ApiResponse(response.json())

    async def ban_member(self, user_id: int, chat_id: Union[str, int]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {'chat_id': chat_id, 'user_id': user_id}

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/banChatMember', data=data)

        return ApiResponse(response.json())

    async def unban_member(self, user_id: int, chat_id: Union[str, int]=None, only_if_banned: bool=False) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {'chat_id': chat_id, 'user_id': user_id}

        if only_if_banned:
            data['only_if_banned'] = only_if_banned

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/unbanChatMember', data=data)

        return ApiResponse(response.json())

    async def restrict_member(self, user_id: int, chat_id: Union[str, int]=None, can_send_messages: bool=None, can_send_audios: bool=None, can_send_documents: bool=None, can_send_photos: bool=None, can_send_videos: bool=None, can_send_video_notes: bool=None, can_send_voice_notes: bool=None, can_send_polls: bool=None, can_send_other_messages: bool=None, can_add_web_page_previews: bool=None, can_change_info: bool=None, can_invite_users: bool=None, can_pin_messages: bool=None, use_independent_chat_permissions: bool=None, until_date: int=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'user_id': user_id
        }

        if can_send_messages is not None:
            data['can_send_messages'] = can_send_messages

        if can_send_audios is not None:
            data['can_send_audios'] = can_send_audios

        if can_send_documents is not None:
            data['can_send_documents'] = can_send_documents

        if can_send_photos is not None:
            data['can_send_photos'] = can_send_photos

        if can_send_videos is not None:
            data['can_send_videos'] = can_send_videos

        if can_send_video_notes is not None:
            data['can_send_video_notes'] = can_send_video_notes

        if can_send_voice_notes is not None:
            data['can_send_voice_notes'] = can_send_voice_notes

        if can_send_polls is not None:
            data['can_send_polls'] = can_send_polls

        if can_send_other_messages is not None:
            data['can_send_other_messages'] = can_send_other_messages

        if can_add_web_page_previews is not None:
            data['can_add_web_page_previews'] = can_add_web_page_previews

        if can_change_info is not None:
            data['can_change_info'] = can_change_info

        if can_invite_users is not None:
            data['can_invite_users'] = can_invite_users

        if can_pin_messages is not None:
            data['can_pin_messages'] = can_pin_messages

        if use_independent_chat_permissions is not None:
            data['use_independent_chat_permissions'] = use_independent_chat_permissions

        if until_date is not None:
            data['until_date'] = until_date

        await self.limiter.acquire()

        response = await self._post(
            f'{self.base_url}/restrictChatMember',
            data=data
        )

        return ApiResponse(response.json())

    async def promote_member(self, user_id: int, chat_id: Union[str, int]=None, can_change_info: bool=None, can_post_messages: bool=None, can_edit_messages: bool=None, can_delete_messages: bool=None, can_manage_video_chats: bool=None, can_invite_users: bool=None, can_restrict_members: bool=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {'chat_id': chat_id, 'user_id': user_id}

        if can_change_info is not None:
            data['can_change_info'] = can_change_info
        if can_post_messages is not None:
            data['can_post_messages'] = can_post_messages
        if can_edit_messages is not None:
            data['can_edit_messages'] = can_edit_messages
        if can_delete_messages is not None:
            data['can_delete_messages'] = can_delete_messages
        if can_manage_video_chats is not None:
            data['can_manage_video_chats'] = can_manage_video_chats
        if can_invite_users is not None:
            data['can_invite_users'] = can_invite_users
        if can_restrict_members is not None:
            data['can_restrict_members'] = can_restrict_members

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/promoteChatMember', data=data)

        return ApiResponse(response.json())

    async def set_chat_photo(self, file: str=None, chat_id: Union[str, int]=None, is_local_file: bool=False, *, photo=None) -> ApiResponse:
        if photo is not None:
            if file is not None:
                raise TypeError('Pass either file or photo, not both.')
            file = photo
        if file is None:
            raise ValueError('A photo file ID, URL or local path is required.')
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id
        }

        if is_local_file:
            response = await self._post_local_file('setChatPhoto', data, 'photo', file)
            return ApiResponse(response.json())

        else:

            data['photo'] = file

            await self.limiter.acquire()

            response = await self._post(f'{self.base_url}/setChatPhoto', data=data)

            return ApiResponse(response.json())

    async def leave_chat(self, chat_id: Union[str, int]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id
        }

        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/leaveChat', data=data)

        return ApiResponse(response.json())

    async def get_chat(self, chat_id: Union[str, int]=None) -> ChatFullInfo:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id
        }

        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/getChat', data=data)

        return ChatFullInfo(response.json())

    async def get_chat_administrators(self, chat_id: Union[str, int]=None) -> ChatAdministratorsResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id
        }
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/getChatAdministrators', data=data)
        return ChatAdministratorsResponse(response.json())

    async def get_chat_member_count(self, chat_id: Union[str, int]=None) -> Union[int, None]:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id
        }
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/getChatMembersCount', data=data)

        data = response.json()

        if data.get("ok"):
            return data.get("result")
        return None

    async def get_chat_members_count(self, chat_id: Union[str, int]=None) -> Union[int, None]:
        return await self.get_chat_member_count(chat_id=chat_id)

    async def get_chat_member(self, user_id: int, chat_id: Union[str, int]=None) -> ChatMember:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'user_id': user_id
        }
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/getChatMember', data=data)
        return ChatMember(response.json())

    async def pin_message(self, message_id: int, chat_id: Union[str, int]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'message_id': message_id
        }
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/pinChatMessage', data=data)

        return ApiResponse(response.json())

    async def unpin_message(self, message_id: int, chat_id: Union[str, int]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'message_id': message_id
        }
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/unpinChatMessage', data=data)

        return ApiResponse(response.json())

    async def unpin_all_message(self, chat_id: Union[str, int]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id
        }
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/unpinAllChatMessages', data=data)

        return ApiResponse(response.json())

    async def set_chat_description(self, description: str, chat_id: Union[str, int]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'description': description
        }
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/setChatDescription', data=data)

        return ApiResponse(response.json())

    async def delete_chat_photo(self, chat_id: Union[str, int]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id
        }
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/deleteChatPhoto', data=data)

        return ApiResponse(response.json())

    async def create_invite_link(self) -> Union[str, None]:
        if not self._bot_username:
            result = await self.get_me()
            if not result.ok or not result.username:
                return None
            self._bot_username = result.username.removeprefix('@')

        return f'https://ble.ir/{self._bot_username}'

    async def revoke_invite_link(self, invite_link: str, chat_id: Union[str, int]=None) -> Union[str, None]:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'invite_link': invite_link
        }

        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/revokeChatInviteLink', data=data)

        data = response.json()

        return data.get("result", {}).get("invite_link") if data.get("ok") else None

    async def export_invite_link(self, chat_id: Union[str, int]=None) -> Union[str, None]:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id
        }
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/exportChatInviteLink', data=data)

        data = response.json()

        return data.get("result") if data.get("ok") else None

    async def edit_message(self, message_id: int, text: str, chat_id: Union[str, int]=None, markup: Union[InLine, Keyboard]=None) -> EditedMessage:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'message_id': message_id,
            'text': text
        }

        if markup:
            data['reply_markup'] = markup

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/editMessageText', data=data)

        return EditedMessage(response.json())

    async def edit_caption(self, message_id: int, caption: str=None, chat_id: Union[str, int]=None, markup: Union[InLine, Keyboard]=None) -> EditedMessage:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'message_id': message_id
        }
        if markup:
            data['reply_markup'] = markup
        if caption is not None:
            data['caption'] = caption

        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/editMessageCaption', data=data)
        return EditedMessage(response.json())

    async def edit_markup(self, message_id: int, markup: Union[InLine, Keyboard], chat_id: Union[str, int]=None) -> EditedMessage:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'message_id': message_id,
            'reply_markup': markup
        }

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/editMessageReplyMarkup', data=data)
        return EditedMessage(response.json())

    async def delete_message(self, message_id: int, chat_id: Union[str, int]=None) -> ApiResponse:
        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'message_id': message_id
        }

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/deleteMessage', data=data)

        return ApiResponse(response.json())

    async def send_invoice(self, title: str, description: str, payload: str, provider_token: str, prices: List[LabeledPrice], chat_id: Union[str, int]=None, photo_url: str=None, reply_to_message_id: int=None, message_thread_id: int=None) -> MessageResponse:
        if not isinstance(prices, list):
            raise TypeError('prices must be a list')
        if not prices:
            raise ValueError('prices list cannot be empty')

        chat_id = self._resolve_chat_id(chat_id)
        data = {
            'chat_id': chat_id,
            'title': title,
            'description': description,
            'payload': payload,
            'provider_token': provider_token,
            'prices': json.dumps([
                item.to_dict() if hasattr(item, 'to_dict') else item
                for item in prices
            ])
        }

        if photo_url:
            data['photo_url'] = photo_url
        if message_thread_id is not None:
            data['message_thread_id'] = message_thread_id
        if reply_to_message_id:
            data['reply_to_message_id'] = reply_to_message_id

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/sendInvoice', data=data)

        return MessageResponse(response.json())

    async def create_invoice_link(self, title: str,
                                  description: str, payload: str, provider_token: str, prices: List[LabeledPrice]) -> Union[str, None]:

        data = {

            'title': title,
            'description': description,
            'payload': payload,
            'provider_token': provider_token
        }

        if not isinstance(prices, list):
            raise TypeError('prices must be a list')
        if not prices:
            raise ValueError('prices list cannot be empty')

        data['prices'] = json.dumps([
            i.to_dict() if hasattr(i, 'to_dict') else i for i in prices
        ])

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/createInvoiceLink', data=data)

        data = response.json()

        if data.get('ok'):

            return data.get('result')
        return None

    async def answer_pre_checkout_query(self, pre_checkout_query_id: str, ok: bool, error_message: str = None) -> ApiResponse:

        data = {'pre_checkout_query_id': pre_checkout_query_id}

        data['ok'] = ok

        if not isinstance(ok, bool):
            raise TypeError('ok must be a bool.')
        if not ok:
            if not isinstance(error_message, str) or not error_message.strip():
                raise ValueError('error_message is required when ok is False.')
            data['error_message'] = error_message

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/answerPreCheckoutQuery', data=data)

        return ApiResponse(response.json())

    async def inquire_transaction(self, transaction_id: str) -> dict:

        data = {
            'transaction_id': transaction_id
        }

        await self.limiter.acquire()

        response = await self._post(f'{self.base_url}/inquireTransaction', data=data)

        return response.json()

    async def create_referral_link(self, payload: Union[str, int]) -> str:
        if not self._bot_username:
            await self._get_bot_username()
        return f"https://ble.ir/{self._bot_username}?start={quote(str(payload), safe='')}"

    async def extract_referral_payload(self, text: str) -> Union[str, None]:

        if not isinstance(text, str):
            return None
        result = text.strip().split(maxsplit=1)
        if len(result) == 2:
            command_parts = result[0].split('@', 1)
            if command_parts[0].lower() != '/start':
                return None
            if len(command_parts) == 2:
                if not self._bot_username:
                    await self._get_bot_username()
                if command_parts[1].casefold() != self._bot_username.casefold():
                    return None
            if result[1].strip():
                return str(result[1].strip())

        return None

    async def create_new_sticker_set(self, user_id: int, name: str, title: str,
                                     sticker: Union[List[Union[InputSticker, dict]], InputSticker, dict],
                                     sticker_format: str = None, sticker_type: str = None) -> dict:
        stickers = sticker if isinstance(sticker, (list, tuple)) else [sticker]
        if not 1 <= len(stickers) <= 50:
            raise ValueError('sticker must contain between 1 and 50 InputSticker items.')

        sticker_data = []
        for item in stickers:
            if isinstance(item, InputSticker):
                item_data = item.to_dict()
            elif isinstance(item, dict):
                item_data = dict(item)
            else:
                raise TypeError('Each sticker must be an InputSticker or dictionary.')

            if not all(key in item_data for key in ('sticker', 'format', 'emoji_list')):
                raise ValueError('Each InputSticker must include sticker, format, and emoji_list.')

            sticker_value = item_data['sticker']
            is_local_file = (
                isinstance(sticker_value, os.PathLike)
                or (isinstance(sticker_value, str) and os.path.isfile(sticker_value))
            )
            if is_local_file:
                uploaded = await self.upload_sticker_file(user_id, sticker_value)
                file_id = (uploaded.get('result') or {}).get('file_id')
                if not file_id:
                    raise RuntimeError('Bale did not return a file_id for the uploaded sticker.')
                item_data['sticker'] = file_id

            sticker_data.append(item_data)

        data = {
            'user_id': user_id,
            'name': name,
            'title': title,
            'sticker': json.dumps(sticker_data, ensure_ascii=False)
        }
        if sticker_format is not None:
            data['sticker_format'] = sticker_format
        if sticker_type is not None:
            data['sticker_type'] = sticker_type

        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/createNewStickerSet', data=data)
        return response.json()

    async def add_sticker_to_set(self, user_id: int, name: str,
                                 sticker: Union[InputSticker, dict]) -> dict:
        if isinstance(sticker, InputSticker):
            sticker_data = sticker.to_dict()
        elif isinstance(sticker, dict):
            sticker_data = dict(sticker)
        else:
            raise TypeError('sticker must be an InputSticker or dictionary.')

        if not all(key in sticker_data for key in ('sticker', 'format', 'emoji_list')):
            raise ValueError('InputSticker must include sticker, format, and emoji_list.')

        sticker_value = sticker_data['sticker']
        is_local_file = (
            isinstance(sticker_value, os.PathLike)
            or (isinstance(sticker_value, str) and os.path.isfile(sticker_value))
        )
        if is_local_file:
            uploaded = await self.upload_sticker_file(user_id, sticker_value)
            file_id = (uploaded.get('result') or {}).get('file_id')
            if not file_id:
                raise RuntimeError('Bale did not return a file_id for the uploaded sticker.')
            sticker_data['sticker'] = file_id

        data = {
            'user_id': user_id,
            'name': name,
            'sticker': json.dumps(sticker_data, ensure_ascii=False)
        }
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/addStickerToSet', data=data)
        return response.json()

    async def upload_sticker_file(self, user_id: int, sticker) -> dict:

        data = {
            'user_id': user_id,
            'sticker': str(sticker) if isinstance(sticker, os.PathLike) else sticker
        }

        is_local_file = (
            isinstance(sticker, os.PathLike)
            or (isinstance(sticker, str) and os.path.isfile(sticker))
        )
        if is_local_file:
            response = await self._post_local_file('uploadStickerFile', data, 'sticker', sticker)
        else:
            await self.limiter.acquire()
            response = await self._post(f'{self.base_url}/uploadStickerFile', data=data)
        return response.json()

    async def create_download_link(self, file_path: str) -> str:

        return f'{self.download_base_url}{file_path}'

    async def _download_one(self, url, destination, progress, progress_lock, index):

        parsed = urlsplit(url) if isinstance(url, str) else None
        if parsed is None or parsed.scheme != 'https' or not parsed.hostname:
            raise ValueError('download URL must be an absolute HTTPS URL.')
        if parsed.username or parsed.password:
            raise ValueError('download URL must not contain credentials.')
        try:
            addresses = await asyncio.to_thread(
                socket.getaddrinfo, parsed.hostname, parsed.port or 443,
                type=socket.SOCK_STREAM
            )
        except OSError as exc:
            raise ValueError('download host could not be resolved.') from exc
        if not addresses:
            raise ValueError('download host could not be resolved.')
        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])
            if not ip.is_global:
                raise ValueError('download URL must resolve only to public IP addresses.')

        from pathlib import Path
        path = Path(destination)
        path.parent.mkdir(parents=True, exist_ok=True)
        downloaded = 0
        started = time.monotonic()
        async with self.session.stream('GET', url, follow_redirects=False) as response:
            response.raise_for_status()
            total = int(response.headers.get('content-length') or 0)
            progress[index] = {
                'name': path.name, 'downloaded': 0, 'total': total,
                'speed': 0.0, 'done': False
            }
            with path.open('wb') as handle:
                async for chunk in response.aiter_bytes(65536):
                    handle.write(chunk)
                    downloaded += len(chunk)
                    elapsed = max(time.monotonic() - started, 0.001)
                    async with progress_lock:
                        progress[index].update(
                            downloaded=downloaded, speed=downloaded / elapsed
                        )
                        self._render_download_progress(progress)

        async with progress_lock:
            elapsed = max(time.monotonic() - started, 0.001)
            progress[index].update(
                downloaded=downloaded, total=total or downloaded,
                speed=downloaded / elapsed, done=True
            )
            self._render_download_progress(progress)
        return True

    def _render_download_progress(self, progress):

        import sys

        rows = []
        for key, item in progress.items():
            if key == '_rendered_lines':
                continue
            total = item['total']
            downloaded = item['downloaded']
            percent = min(downloaded * 100 / total, 100) if total else 0
            filled = int(percent // 5)
            bar = '█' * filled + '░' * (20 - filled)
            speed = item['speed']
            if speed >= 1024 * 1024:
                speed_text = f'{speed / (1024 * 1024):.2f} MB/s'
            elif speed >= 1024:
                speed_text = f'{speed / 1024:.1f} KB/s'
            else:
                speed_text = f'{speed:.0f} B/s'
            def format_size(value):
                if value >= 1048576:
                    return f'{value / 1048576:.2f} MB'
                if value >= 1024:
                    return f'{value / 1024:.1f} KB'
                return f'{value} B'
            if total:
                size_text = f'{format_size(downloaded)}/{format_size(total)}'
                percent_text = f'{percent:5.1f}%'
            else:
                size_text = format_size(downloaded)
                percent_text = '  ... '
            status = 'Done' if item['done'] else 'Downloading'
            rows.append(
                f"{item['name'][:24]:24} [{bar}] {percent_text} "
                f"{size_text} {speed_text} {status}"
            )

        previous = progress.get('_rendered_lines', 0)
        output = []
        if previous > 1:
            output.append(f'\x1b[{previous - 1}A')
        for index, row in enumerate(rows):
            output.append('\r\x1b[2K' + row)
            if index < len(rows) - 1:
                output.append('\n')
        for _ in range(max(0, previous - len(rows))):
            output.append('\n\r\x1b[2K')
        sys.stderr.write(''.join(output))
        sys.stderr.flush()
        progress['_rendered_lines'] = len(rows)

    async def download(self, urls, file_name: str = None, count_synchronic: int = 3):

        self._ensure_session()
        single = isinstance(urls, str)
        if single:
            urls = [urls]
        elif isinstance(urls, (list, tuple)) and urls:
            urls = list(urls)
        else:
            raise TypeError('urls must be a URL string or a non-empty list of URLs.')
        if isinstance(count_synchronic, bool) or not isinstance(count_synchronic, int) or count_synchronic < 1:
            raise ValueError('count_synchronic must be a positive integer.')

        from pathlib import Path
        if file_name is None:
            destinations = [
                unquote(urlsplit(url).path.rstrip('/').split('/')[-1]) or f'download_{i + 1}'
                for i, url in enumerate(urls)
            ]
            used_names = set()
            for index, name in enumerate(destinations):
                candidate = name
                suffix = 2
                stem, extension = os.path.splitext(name)
                while candidate in used_names:
                    candidate = f'{stem}_{suffix}{extension}'
                    suffix += 1
                destinations[index] = candidate
                used_names.add(candidate)
        elif len(urls) == 1:
            destinations = [file_name]
        elif isinstance(file_name, (list, tuple)) and len(file_name) == len(urls):
            destinations = list(file_name)
        else:
            raise ValueError('For multiple URLs, file_name must be a list with one name per URL.')
        for url in urls:
            if not isinstance(url, str):
                raise TypeError('Every URL must be a string.')
        for destination in destinations:
            path = Path(destination)
            if path.name != str(path) or path.name in ('', '.', '..'):
                raise ValueError('file_name must be a file name, not a path.')
        if len(set(map(str, destinations))) != len(destinations):
            raise ValueError('Each download must have a unique destination file name.')

        semaphore = asyncio.Semaphore(count_synchronic)
        progress = {}
        progress_lock = asyncio.Lock()

        async def run_one(index, url, destination):
            async with semaphore:
                return await self._download_one(
                    url, destination, progress, progress_lock, index
                )

        try:
            results = await asyncio.gather(*(
                run_one(i, url, destination)
                for i, (url, destination) in enumerate(zip(urls, destinations))
            ))
        finally:
            if progress.get('_rendered_lines'):
                import sys
                sys.stderr.write('\n')
                sys.stderr.flush()
        return results[0] if single else results

    async def send_chat_action(self, action, chat_id=None):
        chat_id = self._resolve_chat_id(chat_id)
        return await self.send_action(action, chat_id=chat_id)

    async def edit_message_text(self, message_id, text, chat_id=None, reply_markup=None):
        chat_id = self._resolve_chat_id(chat_id)
        return await self.edit_message(message_id, text, markup=reply_markup, chat_id=chat_id)

    async def edit_message_caption(self, message_id, caption=None, chat_id=None, reply_markup=None):
        chat_id = self._resolve_chat_id(chat_id)
        return await self.edit_caption(message_id, caption=caption, markup=reply_markup, chat_id=chat_id)

    async def edit_message_reply_markup(self, message_id, reply_markup, chat_id=None):
        chat_id = self._resolve_chat_id(chat_id)
        return await self.edit_markup(message_id, markup=reply_markup, chat_id=chat_id)

    async def ban_chat_member(self, user_id, chat_id=None):
        chat_id = self._resolve_chat_id(chat_id)
        return await self.ban_member(user_id, chat_id=chat_id)

    async def unban_chat_member(self, user_id, chat_id=None, only_if_banned=False):
        chat_id = self._resolve_chat_id(chat_id)
        return await self.unban_member(user_id, only_if_banned=only_if_banned, chat_id=chat_id)

    async def promote_chat_member(self, user_id, chat_id=None, **permissions):
        chat_id = self._resolve_chat_id(chat_id)
        allowed = {'can_change_info', 'can_post_messages', 'can_edit_messages',
                   'can_delete_messages', 'can_manage_video_chats', 'can_invite_users',
                   'can_restrict_members'}
        return await self.promote_member(user_id, chat_id=chat_id,
            **{k: v for k, v in permissions.items() if k in allowed})

    async def pin_chat_message(self, message_id, chat_id=None):
        chat_id = self._resolve_chat_id(chat_id)
        return await self.pin_message(message_id, chat_id=chat_id)

    async def unpin_chat_message(self, message_id=None, chat_id=None):
        chat_id = self._resolve_chat_id(chat_id)
        if message_id is None:
            return await self.unpin_all_message(chat_id=chat_id)
        return await self.unpin_message(message_id, chat_id=chat_id)

    async def unpin_all_chat_messages(self, chat_id=None):
        chat_id = self._resolve_chat_id(chat_id)
        return await self.unpin_all_message(chat_id=chat_id)

    async def create_chat_invite_link(
        self,
        chat_id: Union[str, int] = None,
        name: str = None,
        expire_date: int = None,
        member_limit: int = None,
        creates_join_request: bool = None
    ) -> Union[str, None]:
        chat_id = self._resolve_chat_id(chat_id)
        data = {'chat_id': chat_id}

        if name is not None:
            data['name'] = name
        if expire_date is not None:
            data['expire_date'] = expire_date
        if member_limit is not None:
            data['member_limit'] = member_limit
        if creates_join_request is not None:
            data['creates_join_request'] = creates_join_request

        await self.limiter.acquire()
        response = await self._post(
            f'{self.base_url}/createChatInviteLink',
            data=data
        )
        result = response.json()

        return result.get('result', {}).get('invite_link') if result.get('ok') else None

    async def export_chat_invite_link(self, chat_id: Union[str, int]=None) -> Union[str, None]:
        chat_id = self._resolve_chat_id(chat_id)
        await self.limiter.acquire()
        response = await self._post(
            f'{self.base_url}/exportChatInviteLink',
            data={'chat_id': chat_id}
        )
        result = response.json()
        return result.get('result') if result.get('ok') else None

    async def revoke_chat_invite_link(self, invite_link, chat_id=None):
        chat_id = self._resolve_chat_id(chat_id)
        return await self.revoke_invite_link(invite_link, chat_id=chat_id)

    async def set_chat_title(self, title, chat_id=None):
        chat_id = self._resolve_chat_id(chat_id)
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/setChatTitle', data={'chat_id': chat_id, 'title': title})
        return ApiResponse(response.json())

    async def create_forum_topic(self, name, chat_id=None):
        chat_id = self._resolve_chat_id(chat_id)
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/createForumTopic', data={'chat_id': chat_id, 'name': name})
        return ApiResponse(response.json())

    async def edit_forum_topic(self, message_thread_id, chat_id=None, name=None):
        chat_id = self._resolve_chat_id(chat_id)
        data = {'chat_id': chat_id, 'message_thread_id': message_thread_id}
        if name is not None:
            data['name'] = name
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/editForumTopic', data=data)
        return ApiResponse(response.json())

    async def delete_forum_topic(self, message_thread_id, chat_id=None):
        chat_id = self._resolve_chat_id(chat_id)
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/deleteForumTopic', data={
            'chat_id': chat_id, 'message_thread_id': message_thread_id})
        return ApiResponse(response.json())

    async def set_my_commands(self, commands):
        payload = [command.to_dict() if hasattr(command, 'to_dict') else command for command in commands]
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/setMyCommands', data={'commands': payload})
        return ApiResponse(response.json())

    async def get_my_commands(self):
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/getMyCommands')
        data = response.json()
        return data.get('result', []) if data.get('ok') else []

    async def delete_my_commands(self):
        await self.limiter.acquire()
        response = await self._post(f'{self.base_url}/deleteMyCommands')
        return ApiResponse(response.json())

    async def download_file(self, file, destination, count_synchronic: int = 3):
        from pathlib import Path

        if isinstance(count_synchronic, bool) or not isinstance(count_synchronic, int) or count_synchronic < 1:
            raise ValueError('count_synchronic must be a positive integer.')
        single = not isinstance(file, (list, tuple))
        files = [file] if single else list(file)
        if not files:
            raise ValueError('file must not be an empty list.')
        if isinstance(destination, (list, tuple)):
            destinations = [Path(item) for item in destination]
            if len(destinations) != len(files):
                raise ValueError('destination must contain one path for each file.')
        elif single:
            destinations = [Path(destination)]
        else:
            directory = Path(destination)
            destinations = [directory for _ in files]

        async def resolve(item):
            result = await self.get_file(item) if isinstance(item, str) else item
            file_path = getattr(result, 'path', None) or getattr(result, 'file_path', None)
            if not file_path:
                raise ValueError('The File object does not contain a file path.')
            return result, file_path

        semaphore = asyncio.Semaphore(count_synchronic)

        async def prepare(item, path):
            async with semaphore:
                resolved, file_path = await resolve(item)
                url = await self.create_download_link(file_path)
                if not single and not isinstance(destination, (list, tuple)):
                    path = path / Path(file_path).name
                return url, path

        prepared = await asyncio.gather(*(
            prepare(item, path) for item, path in zip(files, destinations)
        ))
        urls = [item[0] for item in prepared]
        paths = [item[1] for item in prepared]
        await self._download_files_to_paths(urls, paths, count_synchronic)
        return paths[0] if single else paths

    async def _download_files_to_paths(self, urls, destinations, count_synchronic):
        self._ensure_session()
        if isinstance(count_synchronic, bool) or not isinstance(count_synchronic, int) or count_synchronic < 1:
            raise ValueError('count_synchronic must be a positive integer.')
        semaphore = asyncio.Semaphore(count_synchronic)
        progress = {}
        progress_lock = asyncio.Lock()

        async def run_one(index, url, destination):
            async with semaphore:
                return await self._download_one(
                    url, destination, progress, progress_lock, index
                )

        try:
            await asyncio.gather(*(
                run_one(i, url, destination)
                for i, (url, destination) in enumerate(zip(urls, destinations))
            ))
        finally:
            if progress.get('_rendered_lines'):
                import sys
                sys.stderr.write('\n')
                sys.stderr.flush()

    async def start(self, polling=True, **kwargs):
        if not isinstance(polling, bool):
            raise TypeError('polling must be a bool.')
        professional = kwargs.pop('professional', False)
        if not isinstance(professional, bool):
            raise TypeError('professional must be a bool.')
        self._debug_enabled = professional
        if professional:
            self._debug_updates = 0
            self._debug_errors = 0
            self._debug_total_ms = 0.0
            self._debug_max_ms = 0.0
            self._debug_handler_total_ms = 0.0
            self._debug_handler_max_ms = 0.0
            self._debug_handler_count = 0
            self._debug_last_cpu_time = time.process_time()
            self._debug_last_wall_time = time.perf_counter()
            self._debug_process = psutil.Process() if psutil is not None else None
            if self._debug_process is not None:
                self._debug_process.cpu_percent(interval=None)
        if not polling:
            self.use_webhook = True
        return await self._run(**kwargs)

    async def _extract_user_id(self):
        while True:
            if self._stop_event.is_set() and self.global_queue.empty():
                return
            try:
                raw = await asyncio.wait_for(
                    self.global_queue.get(),
                    timeout=0.5 if self._stop_event.is_set() else None
                )
            except asyncio.TimeoutError:
                if self._stop_event.is_set():
                    return
                continue
            try:
                update = Update(raw, self)
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                _log(logging.ERROR, format_error('Update Parsing Error', exc, include_traceback=self._debug_enabled))
                self.global_queue.task_done()
                continue

            if self._deliver_input_response(update):
                self.global_queue.task_done()
                continue

            self._remember_input_candidate(update)
            user_id = update.user_id
            if self._debug_enabled:
                _log(logging.INFO, 'Professional mode: update received (user_id=%s).', user_id)
            async with self._pending_condition:
                queue = self._queues.setdefault(
                    user_id, asyncio.Queue(self.user_queue_maxsize)
                )
                worker = self._workers.get(user_id)
                if worker is None or worker.done():
                    self._workers[user_id] = asyncio.create_task(self._worker(user_id))

                pending = self._pending_updates.get(user_id)
                if pending or queue.full():
                    await self._pending_condition.wait_for(
                        lambda: (
                            self._pending_count < self._pending_limit
                            or self._stop_event.is_set()
                        )
                    )
                    if self._stop_event.is_set():
                        return
                    queue = self._queues.setdefault(
                        user_id, asyncio.Queue(self.user_queue_maxsize)
                    )
                    worker = self._workers.get(user_id)
                    if worker is None or worker.done():
                        self._workers[user_id] = asyncio.create_task(self._worker(user_id))
                    pending = self._pending_updates.get(user_id)
                    if pending or queue.full():
                        self._pending_updates.setdefault(user_id, deque()).append(update)
                        self._pending_count += 1
                    else:
                        queue.put_nowait(update)
                else:
                    queue.put_nowait(update)

    async def _worker(self, user_id):
        queue = self._queues[user_id]
        current_task = asyncio.current_task()
        try:
            while True:
                pending = self._pending_updates.get(user_id)
                if self._stop_event.is_set() and queue.empty() and not pending:
                    return
                try:
                    update = await asyncio.wait_for(
                        queue.get(), timeout=0.5 if self._stop_event.is_set() else 180
                    )
                except asyncio.TimeoutError:
                    if self._stop_event.is_set():
                        return
                    return
                try:
                    if id(update) in self._input_consumed_updates:
                        self._input_consumed_updates.discard(id(update))
                        self.global_queue.task_done()
                    else:
                        self._remove_input_candidate(update)
                        await self._process_update(update)
                except asyncio.CancelledError:
                    raise
                except Exception as exc:
                    _log(logging.ERROR, format_error('Update Processing Error', exc, include_traceback=self._debug_enabled))
                finally:
                    queue.task_done()
                    async with self._pending_condition:
                        pending = self._pending_updates.get(user_id)
                        if pending:
                            next_update = pending.popleft()
                            if not pending:
                                self._pending_updates.pop(user_id, None)
                            self._pending_count -= 1
                            queue.put_nowait(next_update)
                            self._pending_condition.notify_all()
        finally:
            if self._workers.get(user_id) is current_task:
                self._workers.pop(user_id, None)
                async with self._pending_condition:
                    pending = self._pending_updates.get(user_id)
                    if queue.empty() and pending:
                        queue.put_nowait(pending.popleft())
                        self._pending_count -= 1
                        if not pending:
                            self._pending_updates.pop(user_id, None)
                        self._pending_condition.notify_all()
                    if not queue.empty() and not self._stop_event.is_set():
                        self._workers[user_id] = asyncio.create_task(self._worker(user_id))
                    elif queue.empty() and not pending and self._queues.get(user_id) is queue:
                        self._queues.pop(user_id, None)

    async def _get_bot_username(self):
        result = await self.get_me()
        if not result.ok:
            raise RuntimeError('Bale API could not validate the bot token.')
        self._bot_username = (result.username or '').removeprefix('@')
        if not self._bot_username:
            raise RuntimeError('Bale API did not return the bot username.')
        _log(logging.INFO, '✅ %s Started.', self._bot_username)
        return self._bot_username

    async def _process_update(self, update: Update):
        debug_started = time.perf_counter() if self._debug_enabled else None
        token = self._current_message.set({
            'chat_id': update.chat_id,
            'message_id': update.message_id,
            'user_id': update.user_id,
            'chat_type': update.chat_type,
            '_update': update
        })
        completed = False
        try:
            for item in self.handler:
                matched = True
                for filter_func in item['filter']:
                    try:
                        result = filter_func(update)
                        if inspect.isawaitable(result):
                            result = await result
                        if not result:
                            matched = False
                            break
                    except Exception as exc:
                        if self._debug_enabled:
                            self._debug_errors += 1
                        filter_name = getattr(filter_func, '__name__', 'filter')
                        _log(logging.ERROR,
                            format_error(
                                'Filter Error', exc,
                                context={'Filter': filter_name},
                                include_traceback=self._debug_enabled
                            )
                        )
                        matched = False
                        break
                if matched:
                    handler = item['func']
                    handler_name = getattr(handler, '__name__', 'handler')
                    if self._debug_enabled:
                        _log(logging.INFO, 'Professional mode: executing handler %s.', handler_name)
                    handler_started = time.perf_counter() if self._debug_enabled else None
                    try:
                        result = handler(update)
                        if asyncio.iscoroutine(result) or hasattr(result, '__await__'):
                            await result
                    except asyncio.CancelledError:
                        raise
                    except Exception as exc:
                        if self._debug_enabled:
                            self._debug_errors += 1
                        _log(logging.ERROR,
                            format_error(
                                'Handler Error', exc,
                                context={'Handler': handler_name},
                                include_traceback=self._debug_enabled
                            )
                        )
                    finally:
                        if handler_started is not None:
                            handler_ms = (time.perf_counter() - handler_started) * 1000
                            self._debug_handler_total_ms += handler_ms
                            self._debug_handler_max_ms = max(self._debug_handler_max_ms, handler_ms)
                            self._debug_handler_count += 1
                    break
            completed = True
        finally:
            self._current_message.reset(token)
            if completed:
                self.global_queue.task_done()
            if debug_started is not None:
                elapsed_ms = (time.perf_counter() - debug_started) * 1000
                self._debug_updates += 1
                self._debug_total_ms += elapsed_ms
                self._debug_max_ms = max(self._debug_max_ms, elapsed_ms)
                handler_average = (
                    self._debug_handler_total_ms / self._debug_handler_count
                    if self._debug_handler_count else 0.0
                )
                if self._debug_process is not None:
                    cpu_percent = self._debug_process.cpu_percent(interval=None)
                else:
                    current_wall_time = time.perf_counter()
                    current_cpu_time = time.process_time()
                    elapsed_wall = current_wall_time - self._debug_last_wall_time
                    elapsed_cpu = current_cpu_time - self._debug_last_cpu_time
                    cpu_percent = (elapsed_cpu / elapsed_wall * 100) if elapsed_wall > 0 else 0.0
                    self._debug_last_wall_time = current_wall_time
                    self._debug_last_cpu_time = current_cpu_time

                memory_usage = 'N/A'
                if self._debug_process is not None:
                    memory_usage = f'{self._debug_process.memory_info().rss / (1024 * 1024):.2f} MB'
                elif os.path.exists('/proc/self/statm'):
                    try:
                        with open('/proc/self/statm', 'r', encoding='ascii') as statm:
                            resident_pages = int(statm.read().split()[1])
                        memory_bytes = resident_pages * os.sysconf('SC_PAGE_SIZE')
                        memory_usage = f'{memory_bytes / (1024 * 1024):.2f} MB'
                    except (OSError, ValueError, IndexError):
                        pass

                _log(logging.INFO,
                    '\n========== BAUSON PROFESSIONAL ==========\n'
                    f'Updates processed : {self._debug_updates}\n'
                    f'Errors            : {self._debug_errors}\n'
                    f'Average update    : {self._debug_total_ms / self._debug_updates:.3f} ms\n'
                    f'Max update        : {self._debug_max_ms:.3f} ms\n'
                    f'Average handler   : {handler_average:.3f} ms\n'
                    f'Max handler       : {self._debug_handler_max_ms:.3f} ms\n'
                    f'CPU usage         : {cpu_percent:.2f}%\n'
                    f'Memory usage      : {memory_usage}\n'
                    '=================================='
                )

    async def stop(self):

        self._stop_event.set()
        async with self._pending_condition:
            self._pending_condition.notify_all()
        for waiters in self._input_waiters.values():
            for future in waiters:
                if not future.done():
                    future.cancel()
        self._input_waiters.clear()
        if self._webhook_server is not None:
            self._webhook_server.should_exit = True

    async def close(self):

        await self.stop()
        tasks = {
            task for task in
            [self._poll_task, self._worker_task, *self._workers.values()]
            if task is not None and task is not asyncio.current_task() and not task.done()
        }
        for task in tasks:
            task.cancel()
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
        self._workers.clear()
        self._queues.clear()
        self._input_backlog.clear()
        self._input_consumed_updates.clear()
        async with self._pending_condition:
            self._pending_updates.clear()
            self._pending_count = 0
            self._pending_condition.notify_all()

        if self.use_webhook:
            self._ensure_session()
            try:
                await self.delete_webhook()
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                _log(logging.WARNING, format_error('Webhook Deletion Error', exc, include_traceback=self._debug_enabled))

        if not self.session.is_closed:
            await self.session.aclose()

    def run(self, timeout: int = 15, sleep: float = 0.7,
            webhook_path: str = '/webhook', host: str = '0.0.0.0', port: int = 8000,
            webhook_url: str = None, webhook_secret: str = None,
            professional: bool = False, task=None):

        if callable(timeout):
            if task is not None:
                raise TypeError('Pass the task either as the first argument or as task=, not both.')
            task = timeout
            timeout = 15
        if task is not None and not callable(task):
            raise TypeError('task must be a callable.')

        if not isinstance(professional, bool):
            raise TypeError('professional must be a bool.')
        self._debug_enabled = professional
        if professional:
            self._debug_updates = 0
            self._debug_errors = 0
            self._debug_total_ms = 0.0
            self._debug_max_ms = 0.0
            self._debug_handler_total_ms = 0.0
            self._debug_handler_max_ms = 0.0
            self._debug_handler_count = 0
            self._debug_last_cpu_time = time.process_time()
            self._debug_last_wall_time = time.perf_counter()
            self._debug_process = psutil.Process() if psutil is not None else None
            if self._debug_process is not None:
                self._debug_process.cpu_percent(interval=None)
            _log(logging.INFO, 'Bauson professional mode enabled.')

        try:
            asyncio.get_running_loop()
        except RuntimeError:
            if task is not None:
                return asyncio.run(self._run_task(task))
            return asyncio.run(self._run(
                timeout=timeout, sleep=sleep, webhook_path=webhook_path,
                host=host, port=port, webhook_url=webhook_url,
                webhook_secret=webhook_secret
            ))
        raise RuntimeError(
            'BotClient.run() cannot be called inside a running event loop; '
            'use `await bot.start()` instead.'
        )

    async def _run_task(self, task):
        self._ensure_session()
        try:
            await self._get_bot_username()
            result = task()
            if inspect.isawaitable(result):
                return await result
            return result
        finally:
            await self.close()

    async def _run(self, timeout: int = 15, sleep: float = 0.7,
                   webhook_path: str = '/webhook', host: str = '0.0.0.0', port: int = 8000,
                   webhook_url: str = None, webhook_secret: str = None):

        self._ensure_session()
        self._stop_event.clear()
        self._worker_task = None
        try:

            startup_retry_delay = max(float(sleep), 1.0)
            while not self._stop_event.is_set():
                try:
                    await self._get_bot_username()
                    break
                except asyncio.CancelledError:
                    raise
                except Exception as exc:
                    from ..errors import InvalidTokenError, NetworkError
                    if isinstance(exc, InvalidTokenError):
                        _log(logging.ERROR,
                            '╭─ ❌ Invalid Bot Token\n'
                            '│ Bale rejected the bot token (API error 401).\n'
                            '│ Check that you copied the token correctly.\n'
                            '│ If it is correct, generate a new token and try again.\n'
                            '╰─'
                        )
                        raise
                    if not isinstance(exc, NetworkError):
                        _log(logging.ERROR, format_error('Bot Startup Error', exc, include_traceback=self._debug_enabled))
                        raise
                    _log(logging.ERROR,
                        format_error('Bale API Network Error', exc, include_traceback=self._debug_enabled)
                    )
                    await asyncio.sleep(startup_retry_delay)
                    startup_retry_delay = min(startup_retry_delay * 2, 30.0)

            if self._stop_event.is_set():
                return

            self._worker_task = asyncio.create_task(self._extract_user_id())

            if self.use_webhook:
                if (not isinstance(webhook_path, str) or not webhook_path.startswith('/')
                        or '?' in webhook_path or '#' in webhook_path
                        or '\\' in webhook_path or any(ord(char) < 32 for char in webhook_path)):
                    raise ValueError('webhook_path must be an absolute URL path without query or fragment.')

                if webhook_url is not None and webhook_secret is None:
                    webhook_secret = secrets.token_urlsafe(24)
                route_path = webhook_path.rstrip('/') or ''
                if webhook_secret is not None:
                    webhook_secret = str(webhook_secret)
                    if not re.fullmatch(r'[A-Za-z0-9_-]+', webhook_secret):
                        raise ValueError(
                            'webhook_secret must contain only letters, numbers, underscores or hyphens.'
                        )
                    route_path = f'{route_path}/{webhook_secret}'
                if not route_path:
                    route_path = '/'

                if webhook_url is not None:
                    parsed_url = urlsplit(webhook_url)
                    if parsed_url.scheme != 'https' or not parsed_url.netloc:
                        raise ValueError('webhook_url must be an absolute HTTPS URL base.')
                    registered_path = f'{parsed_url.path.rstrip("/")}{route_path}'
                    registered_url = parsed_url._replace(
                        path=registered_path, query='', fragment=''
                    ).geturl()
                    webhook_response = await self.set_webhook(registered_url)
                    if not webhook_response.ok:
                        raise RuntimeError('Bale API could not register the webhook URL.')

                try:
                    from fastapi import FastAPI, Request
                    import uvicorn
                except ImportError as exc:
                    raise RuntimeError('Webhook mode requires fastapi and uvicorn.') from exc
                app = FastAPI()
                @app.post(route_path)
                async def receive_update(request: Request):
                    payload = await request.json()
                    if not isinstance(payload, dict):
                        from fastapi import HTTPException
                        raise HTTPException(status_code=400, detail='Update payload must be a JSON object.')
                    await self.global_queue.put(payload)
                    return {'ok': True}
                config = uvicorn.Config(app, host=host, port=port, log_level='warning')
                server = uvicorn.Server(config)
                self._webhook_server = server
                try:
                    await server.serve()
                finally:
                    self._webhook_server = None
                return

            try:
                await self.delete_webhook()
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                from ..errors import NetworkError
                if isinstance(exc, NetworkError):
                    _log(logging.ERROR,
                        format_error('Bale API Network Error', exc, include_traceback=self._debug_enabled)
                    )
                else:
                    _log(logging.ERROR, format_error('Webhook Deletion Error', exc, include_traceback=self._debug_enabled))

            retry_delay = max(float(sleep), 0.5)
            while not self._stop_event.is_set():
                try:
                    response = await self.get_updates(
                        offset=self.offset, timeout=timeout, request_timeout=timeout + 5)
                    retry_delay = max(float(sleep), 0.5)
                    if response.get('ok'):
                        updates = response.get('result') or []

                        if updates:



                            last_update_id = updates[-1].get('update_id')
                            if isinstance(last_update_id, int) and not isinstance(last_update_id, bool):
                                self.offset = last_update_id + 1
                            for raw in updates:
                                await self.global_queue.put(raw)
                        else:
                            await asyncio.sleep(retry_delay)
                except asyncio.CancelledError:
                    raise
                except Exception as exc:
                    from ..errors import NetworkError
                    if isinstance(exc, NetworkError):
                        _log(logging.ERROR,
                            format_error('Bale API Network Error', exc, include_traceback=self._debug_enabled)
                        )
                    else:
                        _log(logging.ERROR, format_error('Polling Error', exc, include_traceback=self._debug_enabled))
                    await asyncio.sleep(retry_delay)
                    retry_delay = min(retry_delay * 2, 30.0)
        finally:
            self._stop_event.set()
            if self._worker_task:
                self._worker_task.cancel()
                await asyncio.gather(self._worker_task, return_exceptions=True)
            for task in self._workers.values():
                task.cancel()
            if self._workers:
                await asyncio.gather(*self._workers.values(), return_exceptions=True)
            self._workers.clear()
            self._queues.clear()
            self._input_backlog.clear()
            self._input_consumed_updates.clear()
            if self.global_queue._unfinished_tasks:
                self.global_queue = asyncio.Queue(maxsize=self.global_queue.maxsize)
            async with self._pending_condition:
                self._pending_updates.clear()
                self._pending_count = 0
                self._pending_condition.notify_all()
            self._webhook_server = None
            if not self.session.is_closed:
                await self.session.aclose()


