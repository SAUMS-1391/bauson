"""Soroush Plus Bot API client implemented with Bauson's Bale runtime pattern."""
from __future__ import annotations

import asyncio
import inspect
import json
import logging
import math
import re
from collections import deque
from contextvars import ContextVar
from pathlib import Path
from time import monotonic
from typing import Any, Union
from urllib.parse import urlsplit

import httpx

from ..errors import (
    APIError, InvalidRequestError, InvalidTokenError, NetworkError,
    RateLimitError, format_error,
    redact_secrets,
)
from ..limiter import Limiter
from .keyboards import BotCommand, InputFile, InLine, Keyboard
from .models import (
    ApiResponse, File, GetMeResponse, MessageId, MessageResponse, SendMediaGroupResult,
    SendMediaResult, Update, UserProfilePhotos, WebhookInfo,
)


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.propagate = False
if not logger.handlers:
    _handler = logging.StreamHandler()
    _handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(_handler)


def _log(level, message, *args):
    logger.log(level, message, *args)


def _to_api_value(value):
    if value is None:
        return None
    if isinstance(value, InputFile):
        return str(value.value)
    if hasattr(value, "to_dict"):
        return _to_api_value(value.to_dict())
    if hasattr(value, "value") and value.__class__.__module__.endswith("enums"):
        return value.value
    if isinstance(value, dict):
        return {key: _to_api_value(item) for key, item in value.items() if item is not None}
    if isinstance(value, (list, tuple)):
        return [_to_api_value(item) for item in value]
    return value


class BotClient:
    """Async-first Soroush Plus bot client with Bauson-compatible handlers."""

    def __init__(self, token: str, use_webhook: bool = False,
                 global_queue_maxsize: int = 5000, user_queue_maxsize: int = 20,
                 limit: int = 20, limit_rate: int = 20,
                 base_url: str = "https://api.splus.ir",
                 request_timeout: float = 30.0, parse_mode: str = None):
        if not isinstance(token, str) or not token.strip():
            raise ValueError("Bot token must be a non-empty string.")
        if "token" in token.lower():
            raise ValueError("Replace the placeholder token with a real Soroush bot token.")
        if not isinstance(base_url, str) or not base_url.startswith(("https://", "http://")):
            raise ValueError("base_url must be a valid HTTP(S) URL.")
        if isinstance(request_timeout, bool) or request_timeout <= 0:
            raise ValueError("request_timeout must be greater than zero.")
        if global_queue_maxsize <= 0 or user_queue_maxsize <= 0:
            raise ValueError("Queue sizes must be greater than zero.")

        self.token = token.strip()
        self.api_root = base_url.rstrip("/")
        self.base_url = f"{self.api_root}/bot{self.token}"
        self.download_base_url = f"{self.api_root}/file/bot{self.token}/"
        self.request_timeout = float(request_timeout)
        self.parse_mode = getattr(parse_mode, "value", parse_mode)
        self.use_webhook = bool(use_webhook)
        self.offset = None
        self.handler = []
        self.session = httpx.AsyncClient(timeout=self.request_timeout)
        self._bot_username = None
        self._current_message = ContextVar("current_soroush_message", default=None)
        self.limiter = Limiter(limit=limit, rate=limit_rate)
        self.global_queue = asyncio.Queue(maxsize=global_queue_maxsize)
        self.user_queue_maxsize = user_queue_maxsize
        self._pending_limit = global_queue_maxsize
        self._queues = {}
        self._workers = {}
        self._pending_updates = {}
        self._pending_count = 0
        self._pending_condition = asyncio.Condition()
        self._stop_event = asyncio.Event()
        self._poll_task = None
        self._worker_task = None
        self._webhook_server = None
        self._debug_enabled = False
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
        if current is None or current.get("chat_id") is None:
            raise RuntimeError("chat_id is required outside an update handler.")
        return current["chat_id"]

    def on_update(self, *filter_funcs):
        for item in filter_funcs:
            if not callable(item):
                raise TypeError("Every update filter must be callable.")

        def decorator(handler):
            if not callable(handler):
                raise TypeError("Update handler must be callable.")
            self.handler.append({"func": handler, "filter": tuple(filter_funcs)})
            return handler
        return decorator

    def on_limit(self, time: float = 60, count: int = 5,
                 delete_message: bool = False,
                 text: str = "❌ تا {rest_time} ثانیه دیگه صبر کن..."):
        if isinstance(count, bool) or not isinstance(count, int) or count <= 0:
            raise ValueError("count must be a positive integer.")
        if isinstance(time, bool) or not isinstance(time, (int, float)) or not math.isfinite(time) or time <= 0:
            raise ValueError("time must be a finite positive number.")
        if not isinstance(delete_message, bool) or not isinstance(text, str):
            raise TypeError("delete_message must be bool and text must be str.")

        def decorator(func):
            buckets = {}
            warned = set()
            lock = asyncio.Lock()

            async def wrapper(update):
                user_id = update.user_id
                if user_id is None:
                    result = func(update)
                    return await result if inspect.isawaitable(result) else result
                now = monotonic()
                async with lock:
                    entries = buckets.setdefault(user_id, deque())
                    while entries and entries[0] <= now - time:
                        entries.popleft()
                    exceeded = len(entries) >= count
                    rest = entries[0] + time - now if exceeded else 0
                    first_warning = exceeded and user_id not in warned
                    if exceeded:
                        warned.add(user_id)
                    else:
                        entries.append(now)
                        warned.discard(user_id)
                if not exceeded:
                    result = func(update)
                    return await result if inspect.isawaitable(result) else result
                if first_warning:
                    try:
                        await self.send_message(text.replace("{rest_time}", str(max(1, math.ceil(rest)))), chat_id=update.chat_id)
                    except Exception as exc:
                        _log(logging.WARNING, format_error("Rate Limit Reply Error", exc))
                if delete_message and update.message_id is not None:
                    try:
                        await self.delete_message(update.message_id, chat_id=update.chat_id)
                    except Exception as exc:
                        _log(logging.WARNING, format_error("Rate Limit Delete Error", exc))
                return None
            wrapper.__name__ = getattr(func, "__name__", "handler")
            return wrapper
        return decorator

    @staticmethod
    def _input_value(update, expected_type):
        return {
            "text": update.text,
            "image": update.photo,
            "document": update.document,
            "video": update.video,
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

    async def input(self, text: str, chat_id=None, wait_for=None,
                    time_out=10, type="text"):

        if not isinstance(text, str):
            raise TypeError("text must be a string.")
        if type == "photo":
            type = "image"
        if type not in ("text", "image", "document", "video"):
            raise ValueError("type must be 'text', 'image' (or 'photo'), 'document', or 'video'.")
        if time_out is not None and (
            isinstance(time_out, bool)
            or not isinstance(time_out, (int, float))
            or not math.isfinite(time_out)
            or time_out < 0
        ):
            raise ValueError("time_out must be a finite non-negative number or None.")
        current = self._current_message.get()
        destination = self._resolve_chat_id(chat_id)
        response_chat = wait_for if wait_for is not None else (current.get("chat_id") if current else None)
        if response_chat is None or current is None or current.get("user_id") is None:
            raise RuntimeError("input() must be called from an update handler with a known user ID.")
        if isinstance(response_chat, bool) or not isinstance(response_chat, (str, int)):
            raise TypeError("wait_for must be a chat ID (string or integer).")
        key = (str(response_chat), str(current["user_id"]))
        future = asyncio.get_running_loop().create_future()
        waiter = {"future": future, "expected_type": type}
        self._input_waiters.setdefault(key, []).append(waiter)
        current_update = current.get("_update")
        queued_value = self._take_queued_input_candidate(key, type, current_update)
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
            waiters = self._input_waiters.get(key, [])
            if waiter in waiters:
                waiters.remove(waiter)
            if not waiters:
                self._input_waiters.pop(key, None)
            if not future.done():
                future.cancel()

    def _deliver_input_response(self, update):
        if update.chat_id is None or update.user_id is None:
            return False
        key = (str(update.chat_id), str(update.user_id))
        waiters = self._input_waiters.get(key)
        if not waiters:
            return False
        for waiter in tuple(waiters):
            future = waiter["future"]
            if future.done():
                waiters.remove(waiter)
                continue
            value = self._input_value(update, waiter["expected_type"])
            if value is not None:
                waiters.remove(waiter)
                future.set_result(value)
                if not waiters:
                    self._input_waiters.pop(key, None)
                return True
        if not waiters:
            self._input_waiters.pop(key, None)
        return False

    async def _post(self, url, *args, **kwargs):
        self._ensure_session()
        payload = kwargs.pop("data", None)
        files = kwargs.get("files")
        if payload is not None:
            payload = _to_api_value(payload)
            if files:

                form = {}
                for key, value in payload.items():
                    if value is None:
                        continue
                    if isinstance(value, (dict, list, tuple)):
                        form[key] = json.dumps(value, ensure_ascii=False)
                    elif isinstance(value, bool):
                        form[key] = "true" if value else "false"
                    else:
                        form[key] = str(value)
                kwargs["data"] = form
            else:
                kwargs["json"] = payload
        if kwargs.get("timeout") is None:
            kwargs.pop("timeout", None)
        for attempt in range(4):
            self._ensure_session()
            if isinstance(files, dict):
                for item in files.values():
                    if isinstance(item, tuple) and len(item) > 1 and hasattr(item[1], "seek"):
                        item[1].seek(0)
            try:
                response = await self.session.post(url, *args, **kwargs)
            except (httpx.ConnectError, httpx.ConnectTimeout, httpx.ReadTimeout) as exc:
                if attempt < 3:
                    await asyncio.sleep(min(2 ** attempt, 8))
                    await self.limiter.acquire()
                    continue
                raise NetworkError(redact_secrets(str(exc))) from None
            except httpx.HTTPError as exc:
                raise NetworkError(redact_secrets(str(exc))) from None
            try:
                result = response.json()
            except ValueError:
                result = None
            if isinstance(result, dict) and result.get("ok") in (False, 0):
                code = result.get("error_code")
                description = result.get("description") or "Soroush Plus Bot API request failed."
                if code in (401, 403) and ("token" in description.lower() or code == 401):
                    raise InvalidTokenError(description, error_code=code, payload=result)
                if code == 429:
                    if attempt < 3:
                        retry = (result.get("parameters") or {}).get("retry_after", min(2 ** attempt, 30))
                        try:
                            retry = max(0.0, float(retry))
                        except (TypeError, ValueError):
                            retry = min(2 ** attempt, 30)
                        await asyncio.sleep(retry)
                        await self.limiter.acquire()
                        continue
                    raise RateLimitError(description, error_code=code, payload=result)
                raise InvalidRequestError(description, error_code=code, payload=result)
            if response.is_error:
                detail = response.text[:500]
                raise APIError(f"HTTP {response.status_code}: {detail}", error_code=response.status_code, payload=result)
            if result is None:
                raise APIError("Soroush Plus returned a non-JSON API response.", error_code=response.status_code)
            return response
        raise NetworkError("Soroush API request failed after retries.")

    async def _call(self, method, data=None, *, files=None, timeout=None):
        await self.limiter.acquire()
        response = await self._post(f"{self.base_url}/{method}", data=data or {}, files=files, timeout=timeout)
        return response.json()

    async def _post_local_files(self, endpoint, data, upload_paths):
        opened = []
        files = {}
        multipart_data = dict(data)
        try:
            for field, file_path in upload_paths.items():
                path = Path(file_path)
                try:
                    stream = await asyncio.to_thread(path.open, "rb")
                except OSError as exc:
                    raise OSError(f"Cannot open local file: {path}") from exc
                opened.append(stream)
                files[field] = (path.name, stream)
            await self.limiter.acquire()
            return await self._post(f"{self.base_url}/{endpoint}",
                                    data=multipart_data, files=files)
        finally:
            for stream in opened:
                stream.close()

    async def _post_local_file(self, endpoint, data, field, file_path):
        return await self._post_local_files(endpoint, data, {field: file_path})

    def _media_value(self, value, is_local_file=False):
        if isinstance(value, InputFile):
            return value.value, value.kind == "path"
        return value, bool(is_local_file)

    @staticmethod
    def _validate_caption(caption, *, field="caption"):
        if caption is not None and (
            not isinstance(caption, str) or len(caption) > 1024
        ):
            raise ValueError(f"{field} must contain at most 1024 characters.")

    @staticmethod
    def _validate_local_upload(path, *, max_bytes, field):
        file_path = Path(path)
        try:
            size = file_path.stat().st_size
        except OSError as exc:
            raise OSError(f"Cannot access local file for {field}: {file_path}") from exc
        if size > max_bytes:
            limit_mb = max_bytes / (1024 * 1024)
            raise ValueError(f"{field} exceeds the documented upload limit of {limit_mb:g} MiB.")

    async def get_updates(self, offset: int = None, limit: int = None,
                          timeout: int = None, allowed_updates=None,
                          request_timeout: float = None) -> dict[str, Any]:
        if timeout is not None and (isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 0):
            raise ValueError("timeout must be a non-negative integer.")
        if limit is not None and (isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 100):
            raise ValueError("limit must be between 1 and 100.")
        if request_timeout is not None and (
            isinstance(request_timeout, bool)
            or not isinstance(request_timeout, (int, float))
            or not math.isfinite(request_timeout)
            or request_timeout <= 0
        ):
            raise ValueError("request_timeout must be a finite positive number.")
        data = {"offset": offset, "limit": limit, "timeout": timeout, "allowed_updates": allowed_updates}
        return await self._call("getUpdates", data, timeout=request_timeout)

    async def get_me(self) -> GetMeResponse:
        return GetMeResponse(await self._call("getMe"))

    async def log_out(self) -> ApiResponse:
        return ApiResponse(await self._call("logOut"))

    async def close_bot(self) -> ApiResponse:

        return ApiResponse(await self._call("close"))

    async def set_webhook(self, url: str, certificate=None, ip_address=None,
                          max_connections=None, allowed_updates=None,
                          drop_pending_updates=None):
        parsed = urlsplit(url) if isinstance(url, str) else None
        if parsed is None or parsed.scheme != "https" or not parsed.netloc:
            raise ValueError("url must be an absolute HTTPS URL.")
        if max_connections is not None and (
            isinstance(max_connections, bool) or not isinstance(max_connections, int)
            or not 1 <= max_connections <= 100
        ):
            raise ValueError("max_connections must be an integer between 1 and 100.")
        data = {"url": url, "ip_address": ip_address,
                "max_connections": max_connections,
                "allowed_updates": allowed_updates,
                "drop_pending_updates": drop_pending_updates}
        if certificate is not None:
            path, local = self._media_value(certificate, True)
            if not local:
                raise ValueError("Webhook certificate must be provided as a local file path.")
            response = await self._post_local_file("setWebhook", data, "certificate", path)
        else:
            await self.limiter.acquire()
            response = await self._post(f"{self.base_url}/setWebhook", data=data)
        return ApiResponse(response.json())

    async def delete_webhook(self, drop_pending_updates=None) -> ApiResponse:
        return ApiResponse(await self._call("deleteWebhook", {"drop_pending_updates": drop_pending_updates}))

    async def get_webhook_info(self) -> WebhookInfo:
        return WebhookInfo(await self._call("getWebhookInfo"))

    async def send_message(self, text: str, chat_id: Union[str, int] = None,
                           markup=None, reply_to_message_id: int = None,
                           reply_markup=None, entities=None,
                           disable_web_page_preview=None,
                           allow_sending_without_reply=None) -> MessageResponse:
        if not isinstance(text, str) or not text:
            raise ValueError("text must be a non-empty string.")
        if not 1 <= len(text) <= 4096:
            raise ValueError("text must contain between 1 and 4096 characters.")
        data = {"chat_id": self._resolve_chat_id(chat_id), "text": text,
                "parse_mode": self.parse_mode,
                "entities": entities,
                "disable_web_page_preview": disable_web_page_preview,
                "reply_to_message_id": reply_to_message_id,
                "allow_sending_without_reply": allow_sending_without_reply,
                "reply_markup": reply_markup if reply_markup is not None else markup}
        return MessageResponse(await self._call("sendMessage", data))

    async def reply(self, text: str, markup=None, reply_markup=None) -> MessageResponse:
        current = self._current_message.get()
        if current is None or current.get("chat_id") is None or current.get("message_id") is None:
            raise RuntimeError("reply() must be called while processing an update that contains a chat and message ID.")
        return await self.send_message(text, chat_id=current["chat_id"],
                                       reply_to_message_id=current.get("message_id"),
                                       markup=markup, reply_markup=reply_markup)

    async def forward_message(self, from_chat_id, message_id: int,
                              chat_id=None) -> MessageResponse:
        data = {"chat_id": self._resolve_chat_id(chat_id),
                "from_chat_id": from_chat_id, "message_id": message_id}
        return MessageResponse(await self._call("forwardMessage", data))

    async def copy_message(self, from_chat_id, message_id: int, chat_id=None,
                           caption=None, parse_mode=None, caption_entities=None,
                           reply_markup=None):
        self._validate_caption(caption)
        data = {"chat_id": self._resolve_chat_id(chat_id),
                "from_chat_id": from_chat_id, "message_id": message_id,
                "caption": caption, "parse_mode": getattr(parse_mode, "value", parse_mode) or self.parse_mode,
                "caption_entities": caption_entities, "reply_markup": reply_markup}
        return MessageId(await self._call("copyMessage", data))

    async def _send_media(self, endpoint, field, file=None, chat_id=None,
                          caption=None, reply_to_message_id=None, markup=None,
                          is_local_file=False, *, parse_mode=None,
                          caption_entities=None, reply_markup=None, **extra):
        alternate_file = extra.pop(field, None)
        if file is not None and alternate_file is not None:
            raise ValueError(f"Provide either file or {field}, not both.")
        if file is None:
            file = alternate_file
        if file is None:
            raise ValueError(f"{field} is required.")
        if reply_to_message_id is not None:
            raise NotImplementedError(
                "Soroush Plus Bot API does not document reply_to_message_id for this media method."
            )
        self._validate_caption(caption)
        value, local = self._media_value(file, is_local_file)
        uploads = {}
        data = {"chat_id": self._resolve_chat_id(chat_id),
                "caption": caption,
                "parse_mode": getattr(parse_mode, "value", parse_mode) or self.parse_mode,
                "caption_entities": caption_entities,
                "reply_markup": reply_markup if reply_markup is not None else markup}
        if local:
            self._validate_local_upload(
                value, max_bytes=(10 if field == "photo" else 50) * 1024 * 1024,
                field=field,
            )
            uploads[field] = value
        else:
            data[field] = value
        for key, option in extra.items():
            if isinstance(option, InputFile):
                option_value, option_local = self._media_value(option)
                if option_local:
                    if key == "thumb":
                        self._validate_local_upload(
                            option_value, max_bytes=200 * 1024 - 1, field="thumb"
                        )
                    uploads[key] = option_value
                    data[key] = f"attach://{key}"
                else:
                    data[key] = option_value
            else:
                data[key] = option
        if uploads:
            response = await self._post_local_files(endpoint, data, uploads)
        else:
            return SendMediaResult(await self._call(endpoint, data))
        return SendMediaResult(response.json())

    async def send_photo(self, file=None, chat_id=None, caption=None,
                         reply_to_message_id=None, markup=None, is_local_file=False,
                         *, photo=None, parse_mode=None, caption_entities=None,
                         reply_markup=None):
        return await self._send_media("sendPhoto", "photo", file, chat_id, caption,
                                      reply_to_message_id, markup, is_local_file,
                                      photo=photo, parse_mode=parse_mode,
                                      caption_entities=caption_entities, reply_markup=reply_markup)

    async def send_audio(self, file=None, chat_id=None, caption=None,
                         reply_to_message_id=None, markup=None, is_local_file=False,
                         *, audio=None, parse_mode=None, caption_entities=None,
                         reply_markup=None, duration=None, performer=None,
                         title=None, thumb=None):
        return await self._send_media("sendAudio", "audio", file, chat_id, caption,
                                      reply_to_message_id, markup, is_local_file,
                                      audio=audio, parse_mode=parse_mode,
                                      caption_entities=caption_entities, reply_markup=reply_markup,
                                      duration=duration, performer=performer,
                                      title=title, thumb=thumb)

    async def send_document(self, file=None, chat_id=None, caption=None,
                            reply_to_message_id=None, markup=None, is_local_file=False,
                            *, document=None, parse_mode=None, caption_entities=None,
                            reply_markup=None, thumb=None,
                            disable_content_type_detection=None):
        return await self._send_media("sendDocument", "document", file, chat_id, caption,
                                      reply_to_message_id, markup, is_local_file,
                                      document=document, parse_mode=parse_mode,
                                      caption_entities=caption_entities, reply_markup=reply_markup,
                                      thumb=thumb,
                                      disable_content_type_detection=disable_content_type_detection)

    async def send_video(self, file=None, chat_id=None, caption=None,
                         reply_to_message_id=None, markup=None, is_local_file=False,
                         *, video=None, parse_mode=None, caption_entities=None,
                         reply_markup=None, duration=None, width=None, height=None,
                         thumb=None, supports_streaming=None):
        return await self._send_media("sendVideo", "video", file, chat_id, caption,
                                      reply_to_message_id, markup, is_local_file,
                                      video=video, parse_mode=parse_mode,
                                      caption_entities=caption_entities, reply_markup=reply_markup,
                                      duration=duration, width=width, height=height,
                                      thumb=thumb, supports_streaming=supports_streaming)

    async def send_animation(self, file=None, chat_id=None, caption=None,
                             reply_to_message_id=None, markup=None, is_local_file=False,
                             *, animation=None, parse_mode=None, caption_entities=None,
                             reply_markup=None, duration=None, width=None, height=None,
                             thumb=None):
        return await self._send_media("sendAnimation", "animation", file, chat_id, caption,
                                      reply_to_message_id, markup, is_local_file,
                                      animation=animation, parse_mode=parse_mode,
                                      caption_entities=caption_entities, reply_markup=reply_markup,
                                      duration=duration, width=width, height=height, thumb=thumb)

    async def send_voice(self, file=None, chat_id=None, caption=None,
                         reply_to_message_id=None, markup=None, is_local_file=False,
                         *, voice=None, parse_mode=None, caption_entities=None,
                         reply_markup=None, duration=None):
        return await self._send_media("sendVoice", "voice", file, chat_id, caption,
                                      reply_to_message_id, markup, is_local_file,
                                      voice=voice, parse_mode=parse_mode,
                                      caption_entities=caption_entities, reply_markup=reply_markup,
                                      duration=duration)

    async def send_video_note(self, file=None, chat_id=None, duration=None,
                              length=None, is_local_file=False, *, video_note=None,
                              thumb=None, reply_markup=None):
        selected = file if file is not None else video_note
        if isinstance(selected, InputFile) and selected.kind == "url":
            raise ValueError("Soroush Plus does not support sending video notes by URL.")
        if isinstance(selected, str) and urlsplit(selected).scheme.lower() in {"http", "https"}:
            raise ValueError("Soroush Plus does not support sending video notes by URL.")
        return await self._send_media("sendVideoNote", "video_note", file, chat_id,
                                      None, None, None, is_local_file,
                                      video_note=video_note, duration=duration,
                                      length=length, thumb=thumb,
                                      reply_markup=reply_markup)

    async def send_sticker(self, sticker=None, chat_id=None,
                           markup=None, is_local_file=False, *, file=None,
                           reply_markup=None):
        if sticker is None:
            sticker = file
        if sticker is None:
            raise ValueError("sticker is required.")
        value, local = self._media_value(sticker, is_local_file)
        if local:
            self._validate_local_upload(value, max_bytes=50 * 1024 * 1024, field="sticker")
        else:
            raw_value = str(value)
            parsed_url = urlsplit(raw_value)
            if parsed_url.scheme.lower() in {"http", "https"} and Path(parsed_url.path).suffix.lower() != ".webp":
                raise ValueError("Soroush Plus only supports static WEBP stickers by URL; upload animated/video stickers.")
        data = {"chat_id": self._resolve_chat_id(chat_id),
                "sticker": value,
                "reply_markup": reply_markup if reply_markup is not None else markup}
        if local:
            response = await self._post_local_file("sendSticker", data, "sticker", value)
            return SendMediaResult(response.json())
        return SendMediaResult(await self._call("sendSticker", data))

    async def send_media_group(self, media, chat_id=None) -> SendMediaGroupResult:
        if not isinstance(media, (list, tuple)) or not 2 <= len(media) <= 10:
            raise ValueError("media must contain between 2 and 10 items.")
        items, uploads = [], {}
        for index, raw in enumerate(media, 1):
            raw_data = dict(raw) if isinstance(raw, dict) else raw
            local = bool(raw_data.pop("is_local_file", False)) if isinstance(raw_data, dict) else False
            original_media = raw_data.get("media") if isinstance(raw_data, dict) else getattr(raw_data, "media", None)
            item = _to_api_value(raw_data)
            if not isinstance(item, dict) or item.get("type") not in {
                "audio", "document", "live_photo", "photo", "video"
            }:
                raise ValueError(f"Media item {index} has an unsupported type.")
            if isinstance(original_media, InputFile):
                media_value, local = self._media_value(original_media)
                item["media"] = media_value
            if local:
                path = Path(item["media"])
                self._validate_local_upload(
                    path, max_bytes=(10 if item["type"] == "photo" else 50) * 1024 * 1024,
                    field=f"media item {index}",
                )
                field = f"media_{index}"
                uploads[field] = path
                item["media"] = f"attach://{field}"
            self._validate_caption(item.get("caption"), field=f"media item {index} caption")
            if item.get("type") == "document":
                item["disable_content_type_detection"] = True
            items.append(item)
        grouped_types = {item["type"] for item in items}
        if "audio" in grouped_types and grouped_types != {"audio"}:
            raise ValueError("Audio items can only be grouped with other audio items.")
        if "document" in grouped_types and grouped_types != {"document"}:
            raise ValueError("Document items can only be grouped with other document items.")
        data = {"chat_id": self._resolve_chat_id(chat_id), "media": items}
        if uploads:
            response = await self._post_local_files("sendMediaGroup", data, uploads)
            result = response.json()
        else:
            result = await self._call("sendMediaGroup", data)
        return SendMediaGroupResult(result)

    async def send_location(self, latitude: float, longitude: float,
                            chat_id=None, horizontal_accuracy=None,
                            markup=None, reply_markup=None):
        for name, coordinate, lower, upper in (
            ("latitude", latitude, -90, 90), ("longitude", longitude, -180, 180),
        ):
            if isinstance(coordinate, bool) or not isinstance(coordinate, (int, float)) or not math.isfinite(coordinate) or not lower <= coordinate <= upper:
                raise ValueError(f"{name} must be between {lower} and {upper}.")
        if horizontal_accuracy is not None and (
            isinstance(horizontal_accuracy, bool)
            or not isinstance(horizontal_accuracy, (int, float))
            or not math.isfinite(horizontal_accuracy)
            or not 0 <= horizontal_accuracy <= 1500
        ):
            raise ValueError("horizontal_accuracy must be between 0 and 1500 meters.")
        data = {"chat_id": self._resolve_chat_id(chat_id),
                "latitude": latitude, "longitude": longitude,
                "horizontal_accuracy": horizontal_accuracy,
                "reply_markup": reply_markup if reply_markup is not None else markup}
        return MessageResponse(await self._call("sendLocation", data))

    async def send_contact(self, phone_number: str, first_name: str,
                           chat_id=None, last_name=None, vcard=None,
                           markup=None, reply_markup=None):
        if not isinstance(phone_number, str) or not isinstance(first_name, str):
            raise TypeError("phone_number and first_name must be strings.")
        if vcard is not None and not isinstance(vcard, str):
            raise TypeError("vcard must be a string.")
        if vcard is not None and len(vcard.encode("utf-8")) > 2048:
            raise ValueError("vcard must not exceed 2048 UTF-8 bytes.")
        data = {"chat_id": self._resolve_chat_id(chat_id),
                "phone_number": phone_number, "first_name": first_name,
                "last_name": last_name, "vcard": vcard,
                "reply_markup": reply_markup if reply_markup is not None else markup}
        return MessageResponse(await self._call("sendContact", data))

    async def get_user_profile_photos(
        self, user_id: Union[str, int], offset: int = None, limit: int = None
    ) -> UserProfilePhotos:

        if offset is not None and (
            isinstance(offset, bool) or not isinstance(offset, int) or offset < 0
        ):
            raise ValueError("offset must be a non-negative integer.")
        if limit is not None and (
            isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 100
        ):
            raise ValueError("limit must be between 1 and 100.")
        if user_id is None or isinstance(user_id, bool) or not isinstance(user_id, (str, int)):
            raise TypeError("user_id must be a string or integer.")
        return UserProfilePhotos(await self._call("getUserProfilePhotos", {
            "user_id": user_id, "offset": offset, "limit": limit,
        }))

    async def get_file(self, file_id: str) -> File:
        return File(await self._call("getFile", {"file_id": file_id}))

    async def create_download_link(self, file_path: str) -> str:

        return self.download_base_url + str(file_path).lstrip("/")

    async def _download_one(self, url, destination, progress, progress_lock, index):
        parsed = urlsplit(url) if isinstance(url, str) else None
        expected = urlsplit(self.download_base_url)
        if (
            parsed is None or not parsed.hostname or parsed.username or parsed.password
            or parsed.scheme != expected.scheme or parsed.netloc != expected.netloc
            or not parsed.path.startswith(expected.path)
        ):
            raise ValueError("download URL must be an official Soroush file URL.")

        path = Path(destination)
        await asyncio.to_thread(path.parent.mkdir, parents=True, exist_ok=True)
        downloaded = 0
        started = monotonic()
        try:
            async with self.session.stream(
                "GET", url, timeout=self.request_timeout, follow_redirects=False
            ) as response:
                response.raise_for_status()
                total = int(response.headers.get("content-length") or 0)
                if total > 20 * 1024 * 1024:
                    raise ValueError("Soroush Plus documents a maximum file download size of 20 MB.")
                progress[index] = {
                    "name": path.name, "downloaded": 0, "total": total,
                    "speed": 0.0, "done": False,
                }
                with path.open("wb") as handle:
                    async for chunk in response.aiter_bytes(65536):
                        downloaded += len(chunk)
                        if downloaded > 20 * 1024 * 1024:
                            raise ValueError("Soroush Plus documents a maximum file download size of 20 MB.")
                        handle.write(chunk)
                        elapsed = max(monotonic() - started, 0.001)
                        async with progress_lock:
                            progress[index].update(
                                downloaded=downloaded, speed=downloaded / elapsed
                            )
                            self._render_download_progress(progress)
        except (httpx.HTTPError, OSError) as exc:
            try:
                await asyncio.to_thread(path.unlink, missing_ok=True)
            except OSError:
                pass
            raise NetworkError(redact_secrets(str(exc))) from None
        except Exception:
            try:
                await asyncio.to_thread(path.unlink, missing_ok=True)
            except OSError:
                pass
            raise

        async with progress_lock:
            elapsed = max(monotonic() - started, 0.001)
            progress[index].update(
                downloaded=downloaded, total=total or downloaded,
                speed=downloaded / elapsed, done=True,
            )
            self._render_download_progress(progress)
        return True

    def _render_download_progress(self, progress):
        import sys

        rows = []
        for key, item in progress.items():
            if key == "_rendered_lines":
                continue
            total = item["total"]
            downloaded = item["downloaded"]
            percent = min(downloaded * 100 / total, 100) if total else 0
            filled = int(percent // 5)
            bar = "█" * filled + "░" * (20 - filled)
            speed = item["speed"]
            if speed >= 1024 * 1024:
                speed_text = f"{speed / (1024 * 1024):.2f} MB/s"
            elif speed >= 1024:
                speed_text = f"{speed / 1024:.1f} KB/s"
            else:
                speed_text = f"{speed:.0f} B/s"

            def format_size(value):
                if value >= 1048576:
                    return f"{value / 1048576:.2f} MB"
                if value >= 1024:
                    return f"{value / 1024:.1f} KB"
                return f"{value} B"

            size_text = (
                f"{format_size(downloaded)}/{format_size(total)}" if total
                else format_size(downloaded)
            )
            percent_text = f"{percent:5.1f}%" if total else "  ... "
            status = "Done" if item["done"] else "Downloading"
            rows.append(
                f"{item['name'][:24]:24} [{bar}] {percent_text} "
                f"{size_text} {speed_text} {status}"
            )

        previous = progress.get("_rendered_lines", 0)
        output = []
        if previous > 1:
            output.append(f"\x1b[{previous - 1}A")
        for index, row in enumerate(rows):
            output.append("\r\x1b[2K" + row)
            if index < len(rows) - 1:
                output.append("\n")
        for _ in range(max(0, previous - len(rows))):
            output.append("\n\r\x1b[2K")
        sys.stderr.write("".join(output))
        sys.stderr.flush()
        progress["_rendered_lines"] = len(rows)

    async def _download_files_to_paths(self, urls, destinations, count_synchronic):
        self._ensure_session()
        if isinstance(count_synchronic, bool) or not isinstance(count_synchronic, int) or count_synchronic < 1:
            raise ValueError("count_synchronic must be a positive integer.")
        semaphore = asyncio.Semaphore(count_synchronic)
        progress = {}
        progress_lock = asyncio.Lock()

        async def run_one(index, url, destination):
            async with semaphore:
                return await self._download_one(url, destination, progress, progress_lock, index)

        try:
            await asyncio.gather(*(
                run_one(i, url, destination)
                for i, (url, destination) in enumerate(zip(urls, destinations))
            ))
        finally:
            if progress.get("_rendered_lines"):
                import sys
                sys.stderr.write("\n")
                sys.stderr.flush()

    async def download_file(self, file, destination, count_synchronic: int = 3):

        if isinstance(count_synchronic, bool) or not isinstance(count_synchronic, int) or count_synchronic < 1:
            raise ValueError("count_synchronic must be a positive integer.")
        single = not isinstance(file, (list, tuple))
        files = [file] if single else list(file)
        if not files:
            raise ValueError("file must not be an empty list.")
        if isinstance(destination, (list, tuple)):
            destinations = [Path(item) for item in destination]
            if len(destinations) != len(files):
                raise ValueError("destination must contain one path for each file.")
        elif single:
            destinations = [Path(destination)]
        else:
            directory = Path(destination)
            destinations = [directory for _ in files]

        async def resolve(item):
            result = await self.get_file(item) if isinstance(item, str) else item
            file_path = getattr(result, "file_path", None)
            if file_path is None and isinstance(result, dict):
                file_path = result.get("file_path")
            if not file_path:
                raise ValueError("The File object does not contain file_path.")
            return result, file_path

        semaphore = asyncio.Semaphore(count_synchronic)

        async def prepare(item, path):
            async with semaphore:
                _, file_path = await resolve(item)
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

    async def answer_callback_query(self, callback_id: str, text=None,
                                    show_alert=None, url=None, cache_time=None):
        if text is not None and (not isinstance(text, str) or len(text) > 200):
            raise ValueError("callback answer text must be a string of at most 200 characters.")
        data = {"callback_query_id": callback_id, "text": text,
                "show_alert": show_alert, "url": url, "cache_time": cache_time}
        return ApiResponse(await self._call("answerCallbackQuery", data))

    async def set_my_commands(self, commands, scope=None, language_code=None):
        values = [_to_api_value(item) for item in commands]
        if len(values) > 100:
            raise ValueError("commands must contain at most 100 entries.")
        for item in values:
            if not isinstance(item, dict):
                raise TypeError("Each command must be a BotCommand or dictionary.")
            command, description = item.get("command"), item.get("description")
            if not isinstance(command, str) or not 1 <= len(command) <= 32 or re.fullmatch(r"[a-z0-9_]+", command) is None:
                raise ValueError("Bot commands must be 1-32 characters and use lowercase English letters, digits or underscores.")
            if not isinstance(description, str) or not 1 <= len(description) <= 256:
                raise ValueError("Bot command descriptions must contain 1-256 characters.")
        return ApiResponse(await self._call("setMyCommands", {
            "commands": values, "scope": scope, "language_code": language_code,
        }))

    async def delete_my_commands(self, scope=None, language_code=None):
        return ApiResponse(await self._call("deleteMyCommands", {
            "scope": scope, "language_code": language_code,
        }))

    async def get_my_commands(self, scope=None, language_code=None):
        response = await self._call("getMyCommands", {
            "scope": scope, "language_code": language_code,
        })
        return [BotCommand(item.get("command"), item.get("description"))
                for item in (response.get("result") or []) if isinstance(item, dict)]

    def _edit_target(self, chat_id=None, message_id=None, inline_message_id=None):
        if inline_message_id is not None:
            if chat_id is not None or message_id is not None:
                raise ValueError("Use inline_message_id or chat_id/message_id, not both.")
            return {"inline_message_id": inline_message_id}
        if message_id is None:
            raise ValueError("message_id is required unless inline_message_id is provided.")
        return {"chat_id": self._resolve_chat_id(chat_id), "message_id": message_id}

    async def edit_message_text(self, message_id: int = None, text: str = None,
                                chat_id=None, reply_markup=None, parse_mode=None,
                                entities=None, disable_web_page_preview=None,
                                inline_message_id=None):
        if text is not None and (not isinstance(text, str) or not 1 <= len(text) <= 4096):
            raise ValueError("text must contain between 1 and 4096 characters.")
        data = self._edit_target(chat_id, message_id, inline_message_id)
        data.update({"text": text,
                     "parse_mode": getattr(parse_mode, "value", parse_mode) or self.parse_mode,
                     "entities": entities,
                     "disable_web_page_preview": disable_web_page_preview,
                     "reply_markup": reply_markup})
        return ApiResponse(await self._call("editMessageText", data))

    async def edit_message_caption(self, message_id: int = None, caption=None,
                                   chat_id=None, reply_markup=None,
                                   parse_mode=None, caption_entities=None,
                                   inline_message_id=None):
        self._validate_caption(caption)
        data = self._edit_target(chat_id, message_id, inline_message_id)
        data.update({"caption": caption,
                     "parse_mode": getattr(parse_mode, "value", parse_mode) or self.parse_mode,
                     "caption_entities": caption_entities,
                     "reply_markup": reply_markup})
        return ApiResponse(await self._call("editMessageCaption", data))

    async def edit_message_media(self, message_id: int = None, media=None,
                                 chat_id=None, reply_markup=None,
                                 inline_message_id=None):
        if media is None or not hasattr(media, "to_dict") and not isinstance(media, dict):
            raise TypeError("media must be an InputMedia object or a dictionary.")
        data = self._edit_target(chat_id, message_id, inline_message_id)
        media_value = _to_api_value(media)
        uploads = {}
        raw_media = getattr(media, "media", None) if not isinstance(media, dict) else media.get("media")
        if isinstance(raw_media, InputFile):
            media_path, local = self._media_value(raw_media)
            if local:
                if inline_message_id is not None:
                    raise ValueError("New file uploads are not supported when editing an inline message.")
                media_type = media_value.get("type")
                self._validate_local_upload(
                    media_path, max_bytes=(10 if media_type == "photo" else 50) * 1024 * 1024,
                    field="media",
                )
                uploads["media"] = media_path
                media_value["media"] = "attach://media"
        data.update({"media": media_value, "reply_markup": reply_markup})
        if uploads:
            response = await self._post_local_files("editMessageMedia", data, uploads)
            result = response.json()
        else:
            result = await self._call("editMessageMedia", data)
        return ApiResponse(result)

    async def edit_message_reply_markup(self, message_id: int = None,
                                        reply_markup=None, chat_id=None,
                                        inline_message_id=None):
        data = self._edit_target(chat_id, message_id, inline_message_id)
        data["reply_markup"] = reply_markup
        return ApiResponse(await self._call("editMessageReplyMarkup", data))

    async def edit_message(self, message_id: int, text: str, chat_id=None, markup=None):
        return await self.edit_message_text(message_id, text, chat_id=chat_id,
                                             reply_markup=markup)

    async def edit_caption(self, message_id: int, caption=None, chat_id=None, markup=None):
        return await self.edit_message_caption(message_id, caption, chat_id=chat_id,
                                               reply_markup=markup)

    async def edit_markup(self, message_id: int, markup=None, chat_id=None):
        return await self.edit_message_reply_markup(message_id, markup, chat_id=chat_id)

    async def delete_message(self, message_id: int, chat_id=None):
        return ApiResponse(await self._call("deleteMessage", {
            "chat_id": self._resolve_chat_id(chat_id), "message_id": message_id,
        }))

    async def _extract_user_id(self):
        while True:
            if self._stop_event.is_set() and self.global_queue.empty():
                return
            try:


                raw = await asyncio.wait_for(self.global_queue.get(), timeout=0.5)
            except asyncio.TimeoutError:
                if self._stop_event.is_set():
                    return
                continue
            try:
                update = Update(raw, self)
            except Exception as exc:
                self.global_queue.task_done()
                _log(logging.ERROR, format_error("Soroush Update Parsing Error", exc, include_traceback=self._debug_enabled))
                continue
            if self._deliver_input_response(update):
                self.global_queue.task_done()
                continue
            self._remember_input_candidate(update)
            user_id = update.user_id
            async with self._pending_condition:
                queue = self._queues.setdefault(user_id, asyncio.Queue(self.user_queue_maxsize))
                worker = self._workers.get(user_id)
                if worker is None or worker.done():
                    self._workers[user_id] = asyncio.create_task(self._worker(user_id))
                pending = self._pending_updates.get(user_id)
                if pending or queue.full():
                    await self._pending_condition.wait_for(
                        lambda: self._pending_count < self._pending_limit or self._stop_event.is_set())
                    if self._stop_event.is_set():
                        self.global_queue.task_done()
                        return
                    queue = self._queues.setdefault(user_id, asyncio.Queue(self.user_queue_maxsize))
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

                    update = await asyncio.wait_for(queue.get(), timeout=0.5)
                except asyncio.TimeoutError:
                    if self._stop_event.is_set():
                        return
                    return
                try:
                    if id(update) in self._input_consumed_updates:
                        self._input_consumed_updates.discard(id(update))
                    else:
                        self._remove_input_candidate(update)
                        await self._process_update(update)
                except asyncio.CancelledError:
                    raise
                except Exception as exc:
                    _log(logging.ERROR, format_error("Soroush Update Processing Error", exc, include_traceback=self._debug_enabled))
                finally:
                    queue.task_done()
                    self.global_queue.task_done()
                    async with self._pending_condition:
                        pending = self._pending_updates.get(user_id)
                        if pending:
                            queue.put_nowait(pending.popleft())
                            self._pending_count -= 1
                            if not pending:
                                self._pending_updates.pop(user_id, None)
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
                    elif queue.empty() and not pending:
                        self._queues.pop(user_id, None)

    async def _get_bot_username(self):
        result = await self.get_me()
        if not result.ok:
            raise RuntimeError("Soroush Plus API could not validate the bot token.")
        self._bot_username = (result.username or "").removeprefix("@")
        _log(logging.INFO, "✅ %s Started.", self._bot_username or "Soroush bot")
        return self._bot_username

    async def _process_update(self, update: Update):
        token = self._current_message.set({
            "chat_id": update.chat_id, "message_id": update.message_id,
            "user_id": update.user_id, "chat_type": update.chat_type,
            "_update": update,
        })
        try:
            for item in self.handler:
                matched = True
                for filter_func in item["filter"]:
                    try:
                        result = filter_func(update)
                        if inspect.isawaitable(result):
                            result = await result
                        if not result:
                            matched = False
                            break
                    except Exception as exc:
                        _log(logging.ERROR, format_error(
                            "Filter Error", exc,
                            context={"Filter": getattr(filter_func, "__name__", "filter")},
                            include_traceback=self._debug_enabled))
                        matched = False
                        break
                if matched:
                    handler = item["func"]
                    try:
                        result = handler(update)
                        if inspect.isawaitable(result):
                            await result
                    except asyncio.CancelledError:
                        raise
                    except Exception as exc:
                        _log(logging.ERROR, format_error(
                            "Handler Error", exc,
                            context={"Handler": getattr(handler, "__name__", "handler")},
                            include_traceback=self._debug_enabled))
                    break
        finally:
            self._current_message.reset(token)

    async def start(self, polling=True, **kwargs):
        if not isinstance(polling, bool):
            raise TypeError("polling must be bool.")
        self.use_webhook = not polling
        self._debug_enabled = bool(kwargs.pop("professional", False))
        return await self._run(**kwargs)

    async def stop(self):
        self._stop_event.set()
        async with self._pending_condition:
            self._pending_condition.notify_all()
        for waiters in self._input_waiters.values():
            for waiter in waiters:
                future = waiter["future"]
                if not future.done():
                    future.cancel()
        self._input_waiters.clear()
        if self._webhook_server is not None:
            self._webhook_server.should_exit = True

    async def close(self):
        await self.stop()
        tasks = {task for task in [self._poll_task, self._worker_task, *self._workers.values()]
                 if task is not None and task is not asyncio.current_task() and not task.done()}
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
        if not self.session.is_closed:
            await self.session.aclose()

    def run(self, timeout: int = 15, sleep: float = 0.7,
            webhook_path: str = "/webhook", host: str = "0.0.0.0",
            port: int = 8000, webhook_url: str = None,
            webhook_secret: str = None, professional: bool = False, task=None):
        if callable(timeout):
            if task is not None:
                raise TypeError("Pass task either positionally or as task=, not both.")
            task, timeout = timeout, 15
        if task is not None and not callable(task):
            raise TypeError("task must be callable.")
        self._debug_enabled = bool(professional)
        try:
            asyncio.get_running_loop()
        except RuntimeError:
            if task is not None:
                return asyncio.run(self._run_task(task))
            return asyncio.run(self._run(timeout=timeout, sleep=sleep,
                                         webhook_path=webhook_path, host=host,
                                         port=port, webhook_url=webhook_url,
                                         webhook_secret=webhook_secret))
        raise RuntimeError("BotClient.run() cannot run inside an event loop; use `await bot.start()`.")

    async def _run_task(self, task):
        self._ensure_session()
        try:
            await self._get_bot_username()
            result = task()
            return await result if inspect.isawaitable(result) else result
        finally:
            await self.close()

    async def _run(self, timeout: int = 15, sleep: float = 0.7,
                   webhook_path: str = "/webhook", host: str = "0.0.0.0",
                   port: int = 8000, webhook_url: str = None,
                   webhook_secret: str = None):
        if isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 0:
            raise ValueError("timeout must be a non-negative integer.")
        if (
            isinstance(sleep, bool)
            or not isinstance(sleep, (int, float))
            or not math.isfinite(sleep)
            or sleep < 0
        ):
            raise ValueError("sleep must be a finite non-negative number.")
        self._ensure_session()
        self._stop_event.clear()
        self._worker_task = None
        try:
            retry = max(float(sleep), 1.0)
            while not self._stop_event.is_set():
                try:
                    await self._get_bot_username()
                    break
                except asyncio.CancelledError:
                    raise
                except InvalidTokenError:
                    _log(logging.ERROR, "Soroush Plus rejected the bot token. Check the token and try again.")
                    raise
                except NetworkError as exc:
                    _log(logging.ERROR, format_error("Soroush API Network Error", exc, include_traceback=self._debug_enabled))
                    await asyncio.sleep(retry)
                    retry = min(retry * 2, 30.0)
                except Exception as exc:
                    _log(logging.ERROR, format_error("Bot Startup Error", exc, include_traceback=self._debug_enabled))
                    raise
            if self._stop_event.is_set():
                return
            self._worker_task = asyncio.create_task(self._extract_user_id())
            if self.use_webhook:
                if (not isinstance(webhook_path, str) or not webhook_path.startswith("/")
                    or "?" in webhook_path or "#" in webhook_path or "\\" in webhook_path):
                    raise ValueError("webhook_path must be an absolute path without query or fragment.")
                route_path = webhook_path.rstrip("/") or ""
                if webhook_secret is not None:
                    webhook_secret = str(webhook_secret)
                    if not re.fullmatch(r"[A-Za-z0-9_-]+", webhook_secret):
                        raise ValueError("webhook_secret may contain only letters, numbers, _ and -.")
                    route_path += "/" + webhook_secret
                route_path = route_path or "/"
                if webhook_url is not None:
                    parsed = urlsplit(webhook_url)
                    if parsed.scheme != "https" or not parsed.netloc:
                        raise ValueError("webhook_url must be an absolute HTTPS URL.")
                    full_path = f"{parsed.path.rstrip('/')}{route_path}"
                    registered = parsed._replace(path=full_path, query="", fragment="").geturl()
                    result = await self.set_webhook(registered)
                    if not result.ok:
                        raise RuntimeError("Soroush Plus could not register the webhook URL.")
                try:
                    from fastapi import FastAPI, Request, HTTPException
                    import uvicorn
                except ImportError as exc:
                    raise RuntimeError("Webhook mode requires fastapi and uvicorn.") from exc
                app = FastAPI()

                @app.post(route_path)
                async def receive_update(request: Request):
                    payload = await request.json()
                    if not isinstance(payload, dict):
                        raise HTTPException(status_code=400, detail="Update must be a JSON object.")
                    await self.global_queue.put(payload)
                    return {"ok": True}

                server = uvicorn.Server(uvicorn.Config(app, host=host, port=port, log_level="warning"))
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
                _log(logging.WARNING, format_error("Webhook Deletion Error", exc, include_traceback=self._debug_enabled))
            retry = max(float(sleep), 0.5)
            while not self._stop_event.is_set():
                try:
                    result = await self.get_updates(offset=self.offset, timeout=timeout,
                                                    request_timeout=timeout + 5)
                    retry = max(float(sleep), 0.5)
                    if result.get("ok"):
                        updates = result.get("result") or []
                        if updates:


                            last_id = updates[-1].get("update_id")
                            if isinstance(last_id, int) and not isinstance(last_id, bool):
                                self.offset = last_id + 1
                            for raw in updates:
                                await self.global_queue.put(raw)
                        else:
                            await asyncio.sleep(retry)
                except asyncio.CancelledError:
                    raise
                except Exception as exc:
                    _log(logging.ERROR, format_error("Polling Error", exc, include_traceback=self._debug_enabled))
                    await asyncio.sleep(retry)
                    retry = min(retry * 2, 30.0)
        finally:
            self._stop_event.set()
            if self._worker_task is not None:
                self._worker_task.cancel()
                await asyncio.gather(self._worker_task, return_exceptions=True)
            worker_tasks = list(self._workers.values())
            for worker in worker_tasks:
                worker.cancel()
            if worker_tasks:
                await asyncio.gather(*worker_tasks, return_exceptions=True)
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
