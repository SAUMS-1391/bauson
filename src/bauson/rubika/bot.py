"""Async-first Rubika Bot API client following Bauson's Bale conventions."""
from __future__ import annotations

import asyncio
import inspect
import logging
import math
import hashlib
import json
import os
import mimetypes
from collections import defaultdict, deque
from contextvars import ContextVar
from enum import Enum
from pathlib import Path
from time import monotonic
from urllib.parse import urlsplit

import httpx

from ..errors import (
    APIError,
    InvalidRequestError,
    InvalidTokenError,
    NetworkError,
    RateLimitError,
    format_error,
)
from ..limiter import Limiter
from . import models
from .enums import FileTypeEnum, UpdateEndpointTypeEnum, ChatKeypadTypeEnum
from .keyboards import (InputFile, Metadata, Keyboard, InLine, ReplyKeyboardRemove)


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.propagate = False
if not logger.handlers:
    logger.addHandler(logging.StreamHandler())
for _log_handler in logger.handlers:
    _log_handler.setLevel(logging.INFO)
    _log_handler.setFormatter(logging.Formatter("%(message)s"))


def _log(level, message, *args):
    logger.log(level, message, *args)


_ENDPOINT_PATHS = {
    "ReceiveUpdate": "",
    "ReceiveInlineMessage": "/inline-message",
    "ReceiveQuery": "/query",
    "GetSelectionItem": "/selection-item",
    "SearchSelectionItems": "/search-selection-items",
}


def _api_value(value):

    if value is None:
        return None
    if isinstance(value, InputFile):
        return str(value.value)
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "to_dict"):
        return _api_value(value.to_dict())
    if isinstance(value, dict):
        return {key: _api_value(item) for key, item in value.items() if item is not None}
    if isinstance(value, (list, tuple)):
        return [_api_value(item) for item in value]
    if isinstance(value, Path):
        return str(value)
    return value


def _enum_value(value):
    return value.value if isinstance(value, Enum) else value


class BotClient:
    """Rubika Bot API client with Bauson-style handlers, filters and input()."""

    def __init__(self, token: str, use_webhook: bool = False,
                 global_queue_maxsize: int = 5000, user_queue_maxsize: int = 20,
                 limit: int = 20, limit_rate: int = 20,
                 base_url: str = "https://botapi.rubika.ir/v3",
                 request_timeout: float = 30.0, persist_offset: bool = True,
                 offset_file=None):
        if not isinstance(token, str) or not token.strip():
            raise ValueError("Bot token must be a non-empty string.")
        if token.strip().lower() in {"token", "your_token", "your token"}:
            raise ValueError("Replace the placeholder token with a real Rubika bot token.")
        if not isinstance(base_url, str) or not base_url.startswith(("https://", "http://")):
            raise ValueError("base_url must be an HTTP(S) URL.")
        if (isinstance(request_timeout, bool) or
                not isinstance(request_timeout, (int, float)) or
                not math.isfinite(request_timeout) or request_timeout <= 0):
            raise ValueError("request_timeout must be a finite positive number.")
        if (isinstance(global_queue_maxsize, bool) or not isinstance(global_queue_maxsize, int)
                or global_queue_maxsize <= 0):
            raise ValueError("global_queue_maxsize must be a positive integer.")
        if (isinstance(user_queue_maxsize, bool) or not isinstance(user_queue_maxsize, int)
                or user_queue_maxsize <= 0):
            raise ValueError("user_queue_maxsize must be a positive integer.")

        self.token = token.strip()
        self.api_root = base_url.rstrip("/")
        self.base_url = f"{self.api_root}/{self.token}"
        self.request_timeout = float(request_timeout)
        self.use_webhook = bool(use_webhook)

        self.handler = []
        self.session = httpx.AsyncClient(timeout=self.request_timeout)
        self.limiter = Limiter(limit=limit, rate=limit_rate)

        self.global_queue = asyncio.Queue(maxsize=global_queue_maxsize)
        self.user_queue_maxsize = user_queue_maxsize
        self._user_queues = {}
        self._user_workers = {}
        self._tasks = set()
        self._current_message = ContextVar("current_rubika_message", default=None)
        self._input_waiters = defaultdict(list)
        self._input_backlog = defaultdict(deque)
        self._input_consumed_updates = set()
        self._max_input_backlog = min(global_queue_maxsize, 500)

        self._stop_event = asyncio.Event()
        self._poll_task = None
        self._webhook_server = None
        if not isinstance(persist_offset, bool):
            raise TypeError("persist_offset must be bool.")
        if offset_file is not None and not isinstance(offset_file, (str, Path)):
            raise TypeError("offset_file must be a string, pathlib.Path, or None.")
        if offset_file is not None:
            self._offset_file = Path(offset_file).expanduser()
        elif persist_offset:

            token_key = hashlib.sha256(self.token.encode("utf-8")).hexdigest()
            self._offset_file = Path.home() / ".bauson" / "rubika" / f"{token_key}.json"
        else:
            self._offset_file = None
        self._offset_id = self._load_offset()
        self._bot_username = None
        self._chat_type_cache = {}
        self._debug_enabled = False

    def _ensure_session(self):
        if self.session.is_closed:
            self.session = httpx.AsyncClient(timeout=self.request_timeout)

    def _load_offset(self):

        path = self._offset_file
        if path is None or not path.is_file():
            return None
        try:
            state = json.loads(path.read_text(encoding="utf-8"))
            value = state.get("offset_id") if isinstance(state, dict) else None
            return str(value) if value not in (None, "") else None
        except (OSError, ValueError, TypeError) as exc:
            logger.warning("Could not read Rubika polling cursor (%s); starting without a saved cursor.", exc)
            return None

    async def _save_offset(self, value):

        path = self._offset_file
        if path is None or value in (None, ""):
            return
        value = str(value)

        def write_state():
            path.parent.mkdir(parents=True, exist_ok=True)
            temporary = path.with_name(path.name + ".tmp")
            temporary.write_text(
                json.dumps({"offset_id": value}, ensure_ascii=False),
                encoding="utf-8",
            )
            os.replace(temporary, path)

        try:
            await asyncio.to_thread(write_state)
        except OSError as exc:
            logger.warning("Could not save Rubika polling cursor (%s).", exc)

    async def __aenter__(self):
        self._ensure_session()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        await self.close()

    def _resolve_chat_id(self, chat_id=None):
        if chat_id is not None:
            return str(chat_id)
        current = self._current_message.get()
        if current is None or current.get("chat_id") is None:
            raise RuntimeError("chat_id is required outside an update handler.")
        return str(current["chat_id"])

    def on_update(self, *filter_funcs):
        for func in filter_funcs:
            if not callable(func):
                raise TypeError("Every update filter must be callable.")

        def decorator(handler):
            if not callable(handler):
                raise TypeError("Update handler must be callable.")
            self.handler.append({"func": handler, "filter": tuple(filter_funcs)})
            return handler
        return decorator

    def on_limit(self, time=60, count=5, delete_message=False,
                 text="❌ تا {rest_time} ثانیه دیگه صبر کن..."):
        if isinstance(count, bool) or not isinstance(count, int) or count <= 0:
            raise ValueError("count must be a positive integer.")
        if (isinstance(time, bool) or not isinstance(time, (int, float))
                or not math.isfinite(time) or time <= 0):
            raise ValueError("time must be a finite positive number.")
        if not isinstance(delete_message, bool) or not isinstance(text, str):
            raise TypeError("delete_message must be bool and text must be str.")

        def decorator(handler):
            buckets, warned = {}, set()
            lock = asyncio.Lock()

            async def wrapper(update):
                user_id = update.user_id
                if user_id is None:
                    result = handler(update)
                    return await result if inspect.isawaitable(result) else result
                now = monotonic()
                async with lock:
                    entries = buckets.setdefault(str(user_id), deque())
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
                    result = handler(update)
                    return await result if inspect.isawaitable(result) else result
                if first_warning:
                    try:
                        await self.send_message(
                            text.replace("{rest_time}", str(max(1, math.ceil(rest)))),
                            chat_id=update.chat_id,
                        )
                    except Exception as exc:
                        logger.warning(format_error("Rate Limit Reply Error", exc, include_traceback=self._debug_enabled))
                if delete_message and update.message_id is not None:
                    try:
                        await self.delete_message(update.message_id, chat_id=update.chat_id)
                    except Exception as exc:
                        logger.warning(format_error("Rate Limit Delete Error", exc, include_traceback=self._debug_enabled))
                return None

            wrapper.__name__ = getattr(handler, "__name__", "handler")
            return wrapper
        return decorator


    @staticmethod
    def _input_value(update, expected_type):
        kind = expected_type.lower()
        file = getattr(update, "file", None)
        filename = str(getattr(file, "file_name", "") or "").lower()
        suffix = filename.rsplit(".", 1)[-1] if "." in filename else ""
        photo = file if suffix in {"jpg", "jpeg", "png", "webp", "gif"} else None
        video = file if suffix == "mp4" else None
        audio = file if suffix == "mp3" else None
        document = file if file is not None and not any((photo, video, audio)) else None
        aux_data = getattr(update, "aux_data", None)
        values = {
            "text": getattr(update, "text", None),
            "file": file,
            "document": document,
            "image": photo,
            "photo": photo,
            "video": video,
            "audio": audio,
            "voice": audio,
            "location": getattr(update, "location", None),
            "contact": getattr(update, "contact", getattr(update, "contact_message", None)),
            "sticker": getattr(update, "sticker", None),
            "poll": getattr(update, "poll", None),
            "button": aux_data if getattr(aux_data, "button_id", None) else None,
            "any": getattr(update, "message", None) or update,
        }
        return values.get(kind)

    def _remember_input_candidate(self, update):
        chat_id = getattr(update, "chat_id", None)
        user_id = getattr(update, "user_id", getattr(update, "sender_id", None))
        if chat_id is None or user_id is None:
            return
        if not any((
            getattr(update, "text", None) is not None,
            getattr(update, "file", None) is not None,
            getattr(update, "location", None) is not None,
            getattr(update, "contact", None) is not None,
            getattr(update, "contact_message", None) is not None,
            getattr(update, "sticker", None) is not None,
            getattr(update, "poll", None) is not None,
            getattr(update, "aux_data", None) is not None,
        )):
            return
        key = (str(chat_id), str(user_id))
        backlog = self._input_backlog[key]
        backlog.append(update)
        while len(backlog) > self._max_input_backlog:
            backlog.popleft()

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

    async def input(self, text: str, chat_id=None, wait_for=None, time_out=10, type="text"):

        if not isinstance(text, str):
            raise TypeError("text must be a string.")
        aliases = {"photo": "image", "document": "file"}
        type = aliases.get(type, type)
        allowed = {"text", "file", "image", "video", "audio", "voice", "location",
                   "contact", "sticker", "poll", "button", "any"}
        if type not in allowed:
            raise ValueError("Unsupported input type. See input() documentation for supported types.")
        if time_out is not None and (
            isinstance(time_out, bool) or not isinstance(time_out, (int, float))
            or not math.isfinite(time_out) or time_out < 0
        ):
            raise ValueError("time_out must be a finite non-negative number or None.")

        current = self._current_message.get()
        if current is None or current.get("user_id") is None or current.get("chat_id") is None:
            raise RuntimeError("input() must be called from an update handler with a known user ID.")
        response_chat = str(wait_for if wait_for is not None else current["chat_id"])
        destination = self._resolve_chat_id(chat_id)
        key = (response_chat, str(current["user_id"]))

        future = asyncio.get_running_loop().create_future()
        waiter = {"future": future, "type": type}
        self._input_waiters[key].append(waiter)
        queued = self._take_queued_input_candidate(key, type, current.get("_update"))
        if queued is not None:
            future.set_result(queued)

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
        chat_id = getattr(update, "chat_id", None)
        user_id = getattr(update, "user_id", getattr(update, "sender_id", None))
        if chat_id is None or user_id is None:
            return False
        key = (str(chat_id), str(user_id))
        waiters = self._input_waiters.get(key)
        if not waiters:
            return False
        for waiter in tuple(waiters):
            future = waiter["future"]
            if future.done():
                waiters.remove(waiter)
                continue
            value = self._input_value(update, waiter["type"])
            if value is not None:
                waiters.remove(waiter)
                future.set_result(value)
                if not waiters:
                    self._input_waiters.pop(key, None)
                return True
        if not waiters:
            self._input_waiters.pop(key, None)
        return False

    def _remove_input_candidate(self, update):
        chat_id = getattr(update, "chat_id", None)
        user_id = getattr(update, "user_id", getattr(update, "sender_id", None))
        if chat_id is None or user_id is None:
            return
        key = (str(chat_id), str(user_id))
        backlog = self._input_backlog.get(key)
        if backlog and update in backlog:
            backlog.remove(update)
            if not backlog:
                self._input_backlog.pop(key, None)


    async def _post(self, method, data=None, *, timeout=None):
        await self.limiter.acquire()
        self._ensure_session()
        url = f"{self.base_url}/{method}"
        try:
            response = await self.session.post(
                url,
                json=_api_value(data or {}),
                timeout=self.request_timeout if timeout is None else timeout,
            )
            response.raise_for_status()
            try:
                payload = response.json()
            except ValueError as exc:
                raise APIError("Rubika returned invalid JSON.") from exc
        except httpx.TimeoutException as exc:
            raise NetworkError("Rubika API request timed out.") from exc
        except httpx.HTTPStatusError as exc:
            body = exc.response.text[:500]
            status_code = exc.response.status_code
            if status_code in (401, 403):
                raise InvalidTokenError("Rubika rejected the bot token.", status_code, {"body": body}) from exc
            if status_code == 429:
                raise RateLimitError("Rubika API rate limit exceeded.", 429, {"body": body}) from exc
            raise APIError(f"Rubika HTTP error {status_code}: {body}", status_code) from exc
        except httpx.HTTPError as exc:
            raise NetworkError(str(exc)) from exc

        if not isinstance(payload, dict):
            raise APIError("Unexpected Rubika API response.", payload=payload)
        if payload.get("status") != "OK":
            detail = next((
                payload.get(key) for key in (
                    "status_det", "message", "description", "error_description", "error"
                ) if payload.get(key) not in (None, "")
            ), None)
            if detail is None:


                detail = json.dumps(payload, ensure_ascii=False, default=str)[:1200]
            message = f"Rubika {method} failed: {detail}"
            lowered = str(detail).lower()
            if "token" in lowered or "auth" in lowered:
                raise InvalidTokenError(message, payload=payload)
            error_code = payload.get("error_code", payload.get("code"))
            raise InvalidRequestError(message, error_code=error_code, payload=payload)
        result = payload.get("data")
        return result if result is not None else {}

    async def get_me(self):
        result = models.GetMeResponse(await self._post("getMe"))
        username = getattr(result.bot, "username", None) if result.bot is not None else None
        if username:
            self._bot_username = username
        return result

    async def get_profile(self):

        return await self.get_me()


    async def get_name(self):

        profile = await self.get_me()
        value = getattr(profile.bot, "bot_title", None) if profile.bot else None
        return models.BotName({"value": value}) if value is not None else models.BotName({})

    async def get_welcome_description(self):

        profile = await self.get_me()
        value = getattr(profile.bot, "start_message", None) if profile.bot else None
        return models.BotDescription({"value": value}) if value is not None else models.BotDescription({})

    async def get_description(self):

        profile = await self.get_me()
        value = getattr(profile.bot, "description", None) if profile.bot else None
        return models.BotShortDescription({"value": value}) if value is not None else models.BotShortDescription({})

    async def create_download_link(self, file_path):

        info = await self.get_file(file_path)
        if not info.download_url:
            raise APIError("Rubika getFile response did not contain a download URL.")
        return info.download_url

    async def extract_referral_payload(self, text):

        if not isinstance(text, str):
            return None
        parts = text.strip().split(maxsplit=1)
        if len(parts) != 2:
            return None
        command_token = parts[0]
        command_parts = command_token.split("@", 1)
        if command_parts[0].casefold() != "/start":
            return None
        if len(command_parts) == 2:
            if not self._bot_username:
                await self._get_bot_username()
            if command_parts[1].casefold() != str(self._bot_username).casefold():
                return None
        payload = parts[1].strip()
        return payload or None

    async def get_chat(self, chat_id=None):
        data = await self._post("getChat", {"chat_id": self._resolve_chat_id(chat_id)})
        return models.Chat(data.get("chat", data))

    async def get_chat_member(self, user_id, chat_id=None):

        data = await self._post("getChatMember", {
            "chat_id": self._resolve_chat_id(chat_id),
            "user_id": str(user_id),
        })
        member_data = data.get("chat_member") if isinstance(data, dict) else None
        if not isinstance(member_data, dict):
            member_data = data if isinstance(data, dict) else {}
        result = models.ChatMember(member_data)

        object.__setattr__(result, "status_message", data.get("status_message") if isinstance(data, dict) else None)
        object.__setattr__(result, "api_status", data.get("status") if isinstance(data, dict) else None)
        return result

    async def get_updates(self, offset=None, limit=None, timeout=None, request_timeout=None, *, offset_id=None):

        if offset is not None and offset_id is not None:
            raise TypeError("Pass either offset or offset_id, not both.")
        cursor = offset_id if offset_id is not None else offset
        if timeout is not None:
            raise NotImplementedError("Rubika getUpdates does not document a long-poll timeout; use request_timeout.")
        data = {}
        if cursor is not None:
            data["offset_id"] = str(cursor)
        if limit is not None:
            if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
                raise ValueError("limit must be a positive integer.")
            data["limit"] = limit
        if request_timeout is not None and (
            isinstance(request_timeout, bool) or not isinstance(request_timeout, (int, float))
            or not math.isfinite(request_timeout) or request_timeout <= 0
        ):
            raise ValueError("request_timeout must be a finite positive number.")
        return models.UpdatesPage(
            await self._post("getUpdates", data, timeout=request_timeout), bot=self
        )

    @staticmethod
    def _resolve_markup(markup=None, chat_keypad=None, inline_keypad=None, chat_keypad_type=None):
        if markup is not None:
            if isinstance(markup, ReplyKeyboardRemove):
                chat_keypad = None
                chat_keypad_type = ChatKeypadTypeEnum.Remove
            elif isinstance(markup, InLine):
                inline_keypad = markup
            elif isinstance(markup, Keyboard):
                chat_keypad = markup
            else:
                raise TypeError("markup must be InLine, Keyboard, ReplyKeyboardRemove, or None.")
        if isinstance(chat_keypad, ReplyKeyboardRemove):
            chat_keypad = None
            chat_keypad_type = ChatKeypadTypeEnum.Remove
        if chat_keypad is not None and not isinstance(chat_keypad, Keyboard):
            raise TypeError("chat_keypad must be a Keyboard or None.")
        if inline_keypad is not None and not isinstance(inline_keypad, InLine):
            raise TypeError("inline_keypad must be an InLine or None.")
        return chat_keypad, inline_keypad, chat_keypad_type

    async def send_message(self, text: str, chat_id=None, markup=None,
                           reply_to_message_id=None, reply_markup=None,
                           message_thread_id=None, *, chat_keypad=None,
                           disable_notification=None, inline_keypad=None,
                           chat_keypad_type=None, metadata=None):

        chat_id = self._resolve_chat_id(chat_id)
        if not isinstance(text, str) or not text:
            raise ValueError("text must be a non-empty string.")

        markup = reply_markup if reply_markup is not None else markup
        chat_keypad, inline_keypad, chat_keypad_type = self._resolve_markup(
            markup, chat_keypad, inline_keypad, chat_keypad_type
        )
        if isinstance(metadata, Metadata):
            metadata.validate(text)

        data = {
            "chat_id": chat_id,
            "text": text,
            "chat_keypad": chat_keypad,
            "disable_notification": disable_notification,
            "inline_keypad": inline_keypad,
            "reply_to_message_id": reply_to_message_id,
            "chat_keypad_type": chat_keypad_type,
            "metadata": metadata,
        }
        return models.MessageResponse(await self._post("sendMessage", data))

    async def reply(self, text: str, markup=None, reply_markup=None):

        if not isinstance(text, str) or not text:
            raise ValueError("text must be a non-empty string.")
        current = self._current_message.get()
        if current is None:
            return None
        target_markup = reply_markup if reply_markup is not None else markup
        return await self.send_message(
            text, chat_id=current.get("chat_id"), markup=target_markup,
            reply_to_message_id=current.get("message_id"),
        )

    async def send_poll(self, question, options, chat_id=None):
        if not isinstance(question, str) or not question:
            raise ValueError("question must be a non-empty string.")
        if not isinstance(options, (list, tuple)) or not options or not all(isinstance(item, str) for item in options):
            raise ValueError("options must be a non-empty list of strings.")
        return models.MessageResponse(await self._post("sendPoll", {
            "chat_id": self._resolve_chat_id(chat_id),
            "question": question,
            "options": list(options),
        }))

    async def send_location(self, latitude: float, longitude: float, chat_id=None,
                            horizontal_accuracy: float = None, reply_to_message_id=None,
                            markup=None, *, chat_keypad=None, disable_notification=None,
                            inline_keypad=None, chat_keypad_type=None):
        if horizontal_accuracy is not None:
            raise NotImplementedError("Rubika sendLocation does not document horizontal_accuracy.")
        chat_keypad, inline_keypad, chat_keypad_type = self._resolve_markup(
            markup, chat_keypad, inline_keypad, chat_keypad_type
        )
        data = {
            "chat_id": self._resolve_chat_id(chat_id),
            "latitude": str(latitude),
            "longitude": str(longitude),
            "chat_keypad": chat_keypad,
            "disable_notification": disable_notification,
            "inline_keypad": inline_keypad,
            "reply_to_message_id": reply_to_message_id,
            "chat_keypad_type": chat_keypad_type,
        }
        return models.ApiResponse(await self._post("sendLocation", data))

    async def send_contact(self, phone_number: str, first_name: str, chat_id=None,
                           last_name: str = None, reply_to_message_id=None, markup=None,
                           *, chat_keypad=None, disable_notification=None,
                           inline_keypad=None, chat_keypad_type=None):
        if not isinstance(phone_number, str) or not phone_number:
            raise ValueError("phone_number must be a non-empty string.")
        if not isinstance(first_name, str) or not first_name:
            raise ValueError("first_name must be a non-empty string.")
        chat_keypad, inline_keypad, chat_keypad_type = self._resolve_markup(
            markup, chat_keypad, inline_keypad, chat_keypad_type
        )
        data = {
            "chat_id": self._resolve_chat_id(chat_id),
            "first_name": first_name,
            "last_name": last_name,
            "phone_number": phone_number,
            "chat_keypad": chat_keypad,
            "disable_notification": disable_notification,
            "inline_keypad": inline_keypad,
            "reply_to_message_id": reply_to_message_id,
            "chat_keypad_type": chat_keypad_type,
        }
        return models.ApiResponse(await self._post("sendContact", data))

    async def forward_message(self, from_chat_id, message_id, chat_id=None,
                              message_thread_id=None, *, disable_notification=None):
        if message_thread_id is not None:
            raise NotImplementedError("Rubika forwardMessage does not document message_thread_id.")
        return models.MessageResponse(await self._post("forwardMessage", {
            "from_chat_id": str(from_chat_id),
            "message_id": str(message_id),
            "to_chat_id": self._resolve_chat_id(chat_id),
            "disable_notification": disable_notification,
        }))

    async def edit_message_text(self, message_id, text, chat_id=None, reply_markup=None):
        if not isinstance(text, str) or not text:
            raise ValueError("text must be a non-empty string.")
        result = models.ApiResponse(await self._post("editMessageText", {
            "chat_id": self._resolve_chat_id(chat_id),
            "message_id": str(message_id),
            "text": text,
        }))
        if reply_markup is not None:
            await self.edit_markup(message_id, reply_markup, chat_id=chat_id)
        return result

    async def edit_message_keypad(self, message_id, inline_keypad, chat_id=None):
        return models.ApiResponse(await self._post("editMessageKeypad", {
            "chat_id": self._resolve_chat_id(chat_id),
            "message_id": str(message_id),
            "inline_keypad": inline_keypad,
        }))

    async def edit_message(self, message_id, text, chat_id=None, markup=None):

        result = await self.edit_message_text(
            message_id, text, chat_id=chat_id, reply_markup=markup
        )
        return result

    async def edit_caption(self, message_id, caption=None, chat_id=None, markup=None):
        if caption is None:
            raise ValueError("caption must be provided for Rubika editMessageText.")
        return await self.edit_message(message_id, caption, chat_id=chat_id, markup=markup)

    async def edit_markup(self, message_id, markup, chat_id=None):
        if isinstance(markup, InLine):
            return await self.edit_message_keypad(message_id, markup, chat_id=chat_id)
        if isinstance(markup, ReplyKeyboardRemove):
            return await self.remove_chat_keypad(chat_id=chat_id)
        if isinstance(markup, Keyboard):
            return await self.edit_chat_keypad(chat_id=chat_id, chat_keypad=markup)
        raise TypeError("markup must be InLine, Keyboard, or ReplyKeyboardRemove.")

    async def edit_message_reply_markup(self, message_id, reply_markup, chat_id=None):
        return await self.edit_markup(message_id, reply_markup, chat_id=chat_id)

    async def edit_message_caption(self, message_id, caption=None, chat_id=None, reply_markup=None):
        return await self.edit_caption(
            message_id, caption=caption, chat_id=chat_id, markup=reply_markup
        )

    async def delete_message(self, message_id, chat_id=None):
        return models.ApiResponse(await self._post("deleteMessage", {
            "chat_id": self._resolve_chat_id(chat_id),
            "message_id": str(message_id),
        }))

    async def set_my_commands(self, commands):

        commands = [
            command.to_dict() if hasattr(command, "to_dict") else command
            for command in commands
        ]
        if not all(isinstance(command, dict) for command in commands):
            raise TypeError("commands must contain BotCommand objects or dictionaries.")
        return models.ApiResponse(await self._post("setCommands", {"bot_commands": commands}))

    async def update_bot_endpoints(self, url, type=UpdateEndpointTypeEnum.ReceiveUpdate):
        kind = _enum_value(type)
        if kind not in _ENDPOINT_PATHS:
            raise ValueError(f"Unsupported Rubika endpoint type: {kind!r}.")
        parsed = urlsplit(url) if isinstance(url, str) else None
        if parsed is None or parsed.scheme != "https" or not parsed.netloc:
            raise ValueError("Rubika webhook URL must be an absolute HTTPS URL.")
        return models.ApiResponse(await self._post(
            "updateBotEndpoints", {"url": url, "type": kind}
        ))

    async def set_webhook(self, url: str):

        parsed = urlsplit(url) if isinstance(url, str) else None
        if parsed is None or parsed.scheme != "https" or not parsed.netloc:
            raise ValueError("url must be an absolute HTTPS URL.")
        root = url.rstrip("/")
        results = []
        for endpoint_type, suffix in _ENDPOINT_PATHS.items():
            results.append(await self.update_bot_endpoints(root + suffix, endpoint_type))
        return results[-1] if results else models.ApiResponse({"status": "OK"})

    async def edit_chat_keypad(self, chat_id=None, chat_keypad=None,
                               chat_keypad_type=ChatKeypadTypeEnum.New):
        kind = _enum_value(chat_keypad_type)
        if kind not in {"New", "Remove", "None"}:
            raise ValueError("chat_keypad_type must be 'New', 'Remove', or 'None'.")
        data = {"chat_id": self._resolve_chat_id(chat_id), "chat_keypad_type": kind}
        if kind == "New":
            if chat_keypad is None:
                raise ValueError("chat_keypad is required when chat_keypad_type='New'.")
            data["chat_keypad"] = chat_keypad
        return models.ApiResponse(await self._post("editChatKeypad", data))

    async def remove_chat_keypad(self, chat_id=None):
        return await self.edit_chat_keypad(
            chat_id=chat_id,
            chat_keypad_type=ChatKeypadTypeEnum.Remove,
        )

    async def get_file(self, file_id):
        data = await self._post("getFile", {"file_id": str(file_id)})
        return models.FileInfo(data)

    async def request_send_file(self, type=FileTypeEnum.File):
        kind = _enum_value(type)
        allowed = {item.value for item in FileTypeEnum}
        if kind not in allowed:
            raise ValueError(f"Unsupported Rubika file type: {kind!r}.")
        return models.UploadResult(await self._post("requestSendFile", {"type": kind}))

    @staticmethod
    def _validate_upload(path, kind):
        suffix = path.suffix.lower()
        allowed = {
            "Image": {".jpg", ".jpeg", ".gif", ".png", ".webp"},
            "Video": {".mp4"},
            "Voice": {".mp3"},
            "Music": {".mp3"},
            "Gif": {".mp4"},
        }
        if kind not in {item.value for item in FileTypeEnum}:
            raise ValueError(f"Unsupported Rubika file type: {kind!r}.")
        if kind in allowed and suffix not in allowed[kind]:
            extensions = ", ".join(sorted(allowed[kind]))
            raise ValueError(f"{kind} upload requires one of these extensions: {extensions}.")
        size = path.stat().st_size
        if kind == "Image" and size > 10 * 1024 * 1024:
            raise ValueError("Rubika Image uploads are limited to 10 MB.")
        if kind in ("File", "Video") and size > 50 * 1024 * 1024:
            raise ValueError(f"Rubika {kind} uploads are limited to 50 MB.")

    async def upload_file(self, file, type=FileTypeEnum.File):
        path = Path(file)
        if not path.is_file():
            raise FileNotFoundError(path)
        kind = _enum_value(type)
        self._validate_upload(path, kind)
        request_result = await self.request_send_file(kind)
        upload_url = request_result.upload_url
        if not upload_url:
            raise APIError("Rubika did not return upload_url.")

        self._ensure_session()
        mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        try:
            with path.open("rb") as stream:
                response = await self.session.post(
                    upload_url,
                    files={"file": (path.name, stream, mime)},
                    timeout=self.request_timeout,
                )
            response.raise_for_status()
            payload = response.json()
        except httpx.TimeoutException as exc:
            raise NetworkError("Rubika file upload timed out.") from exc
        except httpx.HTTPStatusError as exc:
            raise APIError(f"Rubika upload HTTP error {exc.response.status_code}: {exc.response.text[:300]}", exc.response.status_code) from exc
        except (httpx.HTTPError, ValueError) as exc:
            raise NetworkError(f"Rubika file upload failed: {exc}") from exc

        if isinstance(payload, dict):
            if payload.get("status") not in (None, "OK"):
                raise APIError(payload.get("status_det", "Rubika file upload failed."), payload=payload)
            result = payload.get("data", payload)
        else:
            result = {}
        file_id = result.get("file_id") if isinstance(result, dict) else None
        if not file_id:
            raise APIError("Rubika upload response did not contain file_id.", payload=payload)
        return models.UploadResult({"file_id": file_id})

    async def send_file(self, file_id=None, chat_id=None, text=None,
                        reply_to_message_id=None, disable_notification=None,
                        chat_keypad=None, inline_keypad=None,
                        chat_keypad_type=None, *, file=None, type=FileTypeEnum.File):
        if isinstance(chat_keypad, ReplyKeyboardRemove):
            chat_keypad = None
            chat_keypad_type = ChatKeypadTypeEnum.Remove
        if file is not None:
            uploaded = await self.upload_file(file, type=type)
            file_id = uploaded.file_id
        if isinstance(file_id, InputFile):
            if file_id.kind == "path":
                uploaded = await self.upload_file(file_id.value, type=type)
                file_id = uploaded.file_id
            elif file_id.kind == "url":
                raise NotImplementedError("Rubika sendFile does not document direct URL input.")
            else:
                file_id = str(file_id.value)
        if not file_id:
            raise ValueError("file_id or file path is required.")
        data = {
            "chat_id": self._resolve_chat_id(chat_id),
            "file_id": str(file_id),
            "text": text,
            "reply_to_message_id": reply_to_message_id,
            "disable_notification": disable_notification,
            "chat_keypad": chat_keypad,
            "inline_keypad": inline_keypad,
            "chat_keypad_type": chat_keypad_type,
        }
        return models.SendMediaResult(await self._post("sendFile", data))

    async def _send_media_compat(self, file, chat_id, caption, reply_to_message_id,
                                 markup, media_type, is_local_file=False):
        if isinstance(file, InputFile):
            if file.kind == "url":
                raise NotImplementedError("Rubika sendFile does not document direct URL input; use InputFile.id() or InputFile.path().")
            if file.kind == "path":
                local_file = file.value
                file_id = None
            else:
                local_file = None
                file_id = file.value
        else:
            is_path = isinstance(file, Path) or is_local_file
            if isinstance(file, str) and not is_path:
                try:
                    is_path = Path(file).is_file()
                except (OSError, ValueError):
                    is_path = False
            if file is not None and is_path:
                local_file = file
                file_id = None
            else:
                local_file = None
                file_id = file
        if local_file is None and file_id is None:
            raise ValueError("A file path or file_id is required.")

        chat_keypad, inline_keypad, keypad_type = self._resolve_markup(markup)
        return await self.send_file(
            file_id=file_id, file=local_file, chat_id=chat_id, text=caption,
            reply_to_message_id=reply_to_message_id, chat_keypad=chat_keypad,
            inline_keypad=inline_keypad, chat_keypad_type=keypad_type, type=media_type,
        )

    async def send_photo(self, file=None, chat_id=None, from_chat_id=None, caption=None,
                         reply_to_message_id=None, markup=None, is_local_file=False,
                         message_thread_id=None, *, photo=None):
        if from_chat_id is not None or message_thread_id is not None:
            raise NotImplementedError("Rubika sendFile does not document from_chat_id or message_thread_id.")
        file = photo if file is None else file
        return await self._send_media_compat(file, chat_id, caption, reply_to_message_id,
                                             markup, FileTypeEnum.Image, is_local_file)

    async def send_audio(self, file=None, chat_id=None, caption=None,
                         reply_to_message_id=None, markup=None, is_local_file=False,
                         message_thread_id=None, *, audio=None):
        if message_thread_id is not None:
            raise NotImplementedError("Rubika sendFile does not document message_thread_id.")
        file = audio if file is None else file
        return await self._send_media_compat(file, chat_id, caption, reply_to_message_id,
                                             markup, FileTypeEnum.Music, is_local_file)

    async def send_document(self, file=None, chat_id=None, caption=None,
                            reply_to_message_id=None, markup=None, is_local_file=False,
                            message_thread_id=None, *, document=None):
        if message_thread_id is not None:
            raise NotImplementedError("Rubika sendFile does not document message_thread_id.")
        file = document if file is None else file
        return await self._send_media_compat(file, chat_id, caption, reply_to_message_id,
                                             markup, FileTypeEnum.File, is_local_file)

    async def send_video(self, file=None, chat_id=None, caption=None,
                         reply_to_message_id=None, markup=None, is_local_file=False,
                         message_thread_id=None, *, video=None):
        if message_thread_id is not None:
            raise NotImplementedError("Rubika sendFile does not document message_thread_id.")
        file = video if file is None else file
        return await self._send_media_compat(file, chat_id, caption, reply_to_message_id,
                                             markup, FileTypeEnum.Video, is_local_file)

    async def send_animation(self, file=None, chat_id=None, caption=None,
                             reply_to_message_id=None, markup=None, is_local_file=False,
                             message_thread_id=None, *, animation=None):
        if message_thread_id is not None:
            raise NotImplementedError("Rubika sendFile does not document message_thread_id.")
        file = animation if file is None else file
        return await self._send_media_compat(file, chat_id, caption, reply_to_message_id,
                                             markup, FileTypeEnum.Gif, is_local_file)

    async def send_voice(self, file=None, chat_id=None, caption=None,
                         reply_to_message_id=None, markup=None, is_local_file=False,
                         message_thread_id=None, *, voice=None):
        if message_thread_id is not None:
            raise NotImplementedError("Rubika sendFile does not document message_thread_id.")
        file = voice if file is None else file
        return await self._send_media_compat(file, chat_id, caption, reply_to_message_id,
                                             markup, FileTypeEnum.Voice, is_local_file)

    async def ban_member(self, user_id, chat_id=None):
        return await self.ban_chat_member(user_id, chat_id=chat_id)

    async def unban_member(self, user_id, chat_id=None, only_if_banned=False):
        if only_if_banned:
            raise NotImplementedError("Rubika unbanChatMember does not document only_if_banned.")
        return await self.unban_chat_member(user_id, chat_id=chat_id)

    async def ban_chat_member(self, user_id, chat_id=None):
        return models.ApiResponse(await self._post("banChatMember", {
            "chat_id": self._resolve_chat_id(chat_id),
            "user_id": str(user_id),
        }))

    async def unban_chat_member(self, user_id, chat_id=None, only_if_banned=False):
        if only_if_banned:
            raise NotImplementedError("Rubika unbanChatMember does not document only_if_banned.")
        return models.ApiResponse(await self._post("unbanChatMember", {
            "chat_id": self._resolve_chat_id(chat_id),
            "user_id": str(user_id),
        }))


    async def download(self, urls, file_name=None, count_synchronic=3):

        if isinstance(count_synchronic, bool) or not isinstance(count_synchronic, int) or count_synchronic < 1:
            raise ValueError("count_synchronic must be a positive integer.")
        single = isinstance(urls, str)
        if single:
            urls = [urls]
        elif isinstance(urls, (list, tuple)) and urls:
            urls = list(urls)
        else:
            raise TypeError("urls must be a URL string or a non-empty list of URLs.")
        if any(not isinstance(url, str) for url in urls):
            raise TypeError("Every URL must be a string.")
        if file_name is None:
            names = [Path(urlsplit(url).path).name or f"download_{index + 1}" for index, url in enumerate(urls)]
        elif single:
            names = [file_name]
        elif isinstance(file_name, (list, tuple)) and len(file_name) == len(urls):
            names = list(file_name)
        else:
            raise ValueError("For multiple URLs, file_name must contain one name per URL.")
        paths = [Path(name) for name in names]
        if any(path.name != str(path) or path.name in ("", ".", "..") for path in paths):
            raise ValueError("file_name must contain file names, not paths.")
        if len({str(path) for path in paths}) != len(paths):
            raise ValueError("Each download must have a unique file name.")

        semaphore = asyncio.Semaphore(count_synchronic)
        async def download_one(url, path):
            parsed = urlsplit(url)
            if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
                raise ValueError("download URL must be an absolute HTTPS URL without credentials.")
            async with semaphore:
                self._ensure_session()
                try:
                    response = await self.session.get(url, timeout=self.request_timeout)
                    response.raise_for_status()
                except httpx.TimeoutException as exc:
                    raise NetworkError("Rubika URL download timed out.") from exc
                except httpx.HTTPStatusError as exc:
                    raise APIError(f"Download HTTP error {exc.response.status_code}.", exc.response.status_code) from exc
                except httpx.HTTPError as exc:
                    raise NetworkError(f"URL download failed: {exc}") from exc
                await asyncio.to_thread(path.write_bytes, response.content)
                return path

        outputs = await asyncio.gather(*(download_one(url, path) for url, path in zip(urls, paths)))
        return outputs[0] if single else outputs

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

        semaphore = asyncio.Semaphore(count_synchronic)

        async def resolve_file(item):
            if isinstance(item, str):
                info = await self.get_file(item)
            elif isinstance(item, models.FileInfo):
                info = item
            elif isinstance(item, models.File):
                file_id = getattr(item, "file_id", None)
                if not file_id:
                    raise ValueError("File object must contain file_id.")
                info = await self.get_file(file_id)
            else:
                file_id = getattr(item, "file_id", None) or getattr(item, "id", None)
                if not file_id:
                    raise TypeError("file must be a file_id string or a Rubika File/FileInfo model.")
                info = await self.get_file(file_id)
            url = getattr(info, "download_url", None)
            if not url:
                raise APIError("Rubika getFile response has no download_url.")
            nested_file = getattr(info, "file", None)
            filename = (getattr(nested_file, "file_name", None) if nested_file else None)
            filename = filename or getattr(info, "file_name", None) or str(
                getattr(item, "file_id", item if isinstance(item, str) else "download")
            )
            return url, Path(str(filename)).name

        async def download_one(item, path, as_directory):
            async with semaphore:
                url, filename = await resolve_file(item)
                if as_directory:
                    path = path / filename
                path.parent.mkdir(parents=True, exist_ok=True)
                self._ensure_session()
                try:
                    response = await self.session.get(url, timeout=self.request_timeout)
                    response.raise_for_status()
                except httpx.TimeoutException as exc:
                    raise NetworkError("Rubika file download timed out.") from exc
                except httpx.HTTPStatusError as exc:
                    raise APIError(
                        f"Rubika download HTTP error {exc.response.status_code}: {exc.response.text[:300]}",
                        exc.response.status_code,
                    ) from exc
                except httpx.HTTPError as exc:
                    raise NetworkError(f"Rubika file download failed: {exc}") from exc
                await asyncio.to_thread(path.write_bytes, response.content)
                return path

        as_directory = not single and not isinstance(destination, (list, tuple))
        return_values = await asyncio.gather(*(
            download_one(item, path, as_directory)
            for item, path in zip(files, destinations)
        ))
        return return_values[0] if single else return_values


    @staticmethod
    async def _run_filters(filters_, update):
        for func in filters_:
            result = func(update)
            if inspect.isawaitable(result):
                result = await result
            if not result:
                return False
        return True

    async def _process_update(self, update):
        token = self._current_message.set({
            "chat_id": update.chat_id,
            "message_id": update.message_id,
            "user_id": update.user_id,
            "chat_type": update.chat_type,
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
                    except asyncio.CancelledError:
                        raise
                    except Exception as exc:
                        filter_name = getattr(filter_func, "__name__", "filter")
                        logger.error(format_error(
                            "Filter Error", exc, context={"Filter": filter_name},
                            include_traceback=self._debug_enabled,
                        ))
                        matched = False
                        break
                if matched:
                    handler = item["func"]
                    handler_name = getattr(handler, "__name__", "handler")
                    try:
                        result = handler(update)
                        if inspect.isawaitable(result):
                            await result
                    except asyncio.CancelledError:
                        raise
                    except Exception as exc:
                        logger.error(format_error(
                            "Handler Error", exc, context={"Handler": handler_name},
                            include_traceback=self._debug_enabled,
                        ))
                    break
        finally:
            self._current_message.reset(token)

    async def _dispatch_raw(self, raw):
        endpoint_type = raw.get("__endpoint_type") if isinstance(raw, dict) else None
        payload = raw.get("payload") if endpoint_type else raw
        update = models.Update(payload, self, endpoint_type=endpoint_type)
        if self._deliver_input_response(update):
            return
        self._remember_input_candidate(update)
        await self._put_user_update(update)

    async def _put_user_update(self, update):
        user_key = str(update.user_id) if update.user_id is not None else "__rubika_global__"
        queue = self._user_queues.get(user_key)
        if queue is None:
            queue = asyncio.Queue(maxsize=self.user_queue_maxsize)
            self._user_queues[user_key] = queue
        try:
            queue.put_nowait(update)
        except asyncio.QueueFull:


            pending_put = asyncio.create_task(queue.put(update))
            self._track_task(pending_put)
        worker = self._user_workers.get(user_key)
        if worker is None or worker.done():
            worker = asyncio.create_task(self._user_worker(user_key))
            self._user_workers[user_key] = worker
            self._track_task(worker)

    def _track_task(self, task):
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)

    async def _queue_worker(self):
        while not self._stop_event.is_set():
            try:
                raw = await asyncio.wait_for(self.global_queue.get(), timeout=0.5)
            except asyncio.TimeoutError:
                continue
            try:
                await self._dispatch_raw(raw)
            except asyncio.CancelledError:
                raise
            except Exception as exc:
                logger.error(format_error("Rubika Update Dispatch Error", exc, include_traceback=self._debug_enabled))
            finally:
                self.global_queue.task_done()

    async def _user_worker(self, user_key):
        queue = self._user_queues[user_key]
        current = asyncio.current_task()
        try:
            while not self._stop_event.is_set() or not queue.empty():
                try:
                    update = await asyncio.wait_for(queue.get(), timeout=0.5)
                except asyncio.TimeoutError:
                    if self._stop_event.is_set():
                        return
                    continue
                try:
                    if id(update) in self._input_consumed_updates:
                        self._input_consumed_updates.discard(id(update))
                    else:
                        self._remove_input_candidate(update)
                        await self._process_update(update)
                except asyncio.CancelledError:
                    raise
                except Exception as exc:
                    logger.error(format_error("Rubika Update Processing Error", exc, include_traceback=self._debug_enabled))
                finally:
                    queue.task_done()
        finally:
            if self._user_workers.get(user_key) is current:
                self._user_workers.pop(user_key, None)
                if queue.empty():
                    self._user_queues.pop(user_key, None)
                elif not self._stop_event.is_set():
                    worker = asyncio.create_task(self._user_worker(user_key))
                    self._user_workers[user_key] = worker
                    self._track_task(worker)

    async def _poll(self, limit=100, sleep=0.5):
        while not self._stop_event.is_set():
            try:
                page = await self.get_updates(offset_id=self._offset_id, limit=limit)
                if page.updates and page.next_offset_id in (None, ""):


                    raise APIError(
                        "Rubika getUpdates returned updates without next_offset_id; "
                        "polling was stopped to prevent duplicate dispatch."
                    )
                if page.updates and self._offset_id is not None and str(page.next_offset_id) == str(self._offset_id):
                    raise APIError(
                        "Rubika getUpdates did not advance next_offset_id; "
                        "polling was stopped to prevent duplicate dispatch."
                    )
                for update in page.updates:
                    await self.global_queue.put(update.to_dict())
                if page.next_offset_id not in (None, ""):
                    self._offset_id = str(page.next_offset_id)
                    await self._save_offset(self._offset_id)
                if not page.updates:
                    await asyncio.sleep(sleep)
            except asyncio.CancelledError:
                raise
            except APIError as exc:
                logger.error(format_error("Rubika Polling Error", exc, include_traceback=self._debug_enabled))
                if "without next_offset_id" in str(exc) or "did not advance next_offset_id" in str(exc):
                    self._stop_event.set()
                    return
                await asyncio.sleep(max(sleep, 1.0))
            except Exception as exc:
                logger.error(format_error("Rubika Polling Error", exc, include_traceback=self._debug_enabled))
                await asyncio.sleep(max(sleep, 1.0))

    async def _discard_pending_updates(self, limit=100):

        skipped = 0
        while not self._stop_event.is_set():
            page = await self.get_updates(offset_id=self._offset_id, limit=limit)
            if page.updates and page.next_offset_id in (None, ""):
                raise APIError(
                    "Rubika getUpdates returned pending updates without next_offset_id; "
                    "cannot safely skip the backlog."
                )
            if page.updates and self._offset_id is not None and str(page.next_offset_id) == str(self._offset_id):
                raise APIError("Rubika getUpdates did not advance next_offset_id; cannot safely skip the backlog.")
            skipped += len(page.updates)
            if page.next_offset_id not in (None, ""):
                self._offset_id = str(page.next_offset_id)
                await self._save_offset(self._offset_id)
            if not page.updates:
                break
        return skipped

    async def _get_bot_username(self):
        result = await self.get_me()
        if result.bot is None:
            raise RuntimeError("Rubika API did not return bot information.")
        username = (getattr(result.bot, "username", None) or
                    getattr(result.bot, "bot_title", None) or
                    getattr(result.bot, "title", None))
        if not username:
            raise RuntimeError("Rubika API did not return a bot username or title.")
        self._bot_username = str(username).removeprefix("@")
        _log(logging.INFO, "✅ %s Started.", self._bot_username)
        return self._bot_username


    async def start(self, polling=True, *, drop_pending_updates=False):
        if not isinstance(polling, bool):
            raise TypeError("polling must be bool.")
        if not isinstance(drop_pending_updates, bool):
            raise TypeError("drop_pending_updates must be bool.")
        if drop_pending_updates and not polling:
            raise ValueError("drop_pending_updates is only available in polling mode.")
        self.use_webhook = not polling
        return await self._run(drop_pending_updates=drop_pending_updates)

    async def stop(self):
        self._stop_event.set()
        for waiters in self._input_waiters.values():
            for future in waiters:
                if not future.done():
                    future.cancel()
        self._input_waiters.clear()
        if self._webhook_server is not None:
            self._webhook_server.should_exit = True

    async def close(self):
        await self.stop()
        tasks = [task for task in [self._poll_task, *self._tasks, *self._user_workers.values()]
                 if task and task is not asyncio.current_task() and not task.done()]
        for task in tasks:
            task.cancel()
        if tasks:
            await asyncio.gather(*tasks, return_exceptions=True)
        self._tasks.clear()
        self._user_queues.clear()
        self._user_workers.clear()
        self._input_backlog.clear()
        self._input_consumed_updates.clear()
        if not self.session.is_closed:
            await self.session.aclose()

    def run(self, timeout: int = 15, sleep: float = 0.7,
            webhook_path: str = "/webhook", host: str = "0.0.0.0", port: int = 8000,
            webhook_url: str = None, webhook_secret: str = None,
            professional: bool = False, task=None, *, webhook_endpoint_types=None,
            drop_pending_updates: bool = False):
        if callable(timeout):
            if task is not None:
                raise TypeError("Pass the task either as the first argument or as task=, not both.")
            task = timeout
            timeout = 15
        if task is not None and not callable(task):
            raise TypeError("task must be a callable.")
        if not isinstance(professional, bool):
            raise TypeError("professional must be a bool.")
        if not isinstance(drop_pending_updates, bool):
            raise TypeError("drop_pending_updates must be a bool.")
        if webhook_secret is not None:
            raise NotImplementedError("Rubika updateBotEndpoints does not document a webhook secret token.")
        self._debug_enabled = professional
        if webhook_url is not None:
            self.use_webhook = True
        if drop_pending_updates and self.use_webhook:
            raise ValueError("drop_pending_updates is only available in polling mode.")
        try:
            asyncio.get_running_loop()
        except RuntimeError:
            if task is not None:
                return asyncio.run(self._run_task(task))
            return asyncio.run(self._run(
                timeout=timeout, sleep=sleep, webhook_path=webhook_path,
                host=host, port=port, webhook_url=webhook_url,
                webhook_endpoint_types=webhook_endpoint_types,
                drop_pending_updates=drop_pending_updates,
            ))
        raise RuntimeError("BotClient.run() cannot run inside an event loop; use `await bot.start()`.")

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

    async def _run(self, timeout=15, sleep=0.7, webhook_path="/webhook",
                   host="0.0.0.0", port=8000, webhook_url=None,
                   webhook_endpoint_types=None, drop_pending_updates=False):
        if isinstance(sleep, bool) or not isinstance(sleep, (int, float)) or sleep < 0:
            raise ValueError("sleep must be non-negative.")
        if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or timeout <= 0:
            raise ValueError("timeout must be positive.")
        self._ensure_session()
        self._stop_event.clear()
        startup_delay = 1.0
        while not self._stop_event.is_set():
            try:
                await self._get_bot_username()
                break
            except asyncio.CancelledError:
                raise
            except InvalidTokenError as exc:
                logger.error(format_error("Invalid Bot Token", exc, include_traceback=self._debug_enabled))
                raise
            except NetworkError as exc:
                logger.error(format_error("Rubika API Network Error", exc, include_traceback=self._debug_enabled))
                await asyncio.sleep(startup_delay)
                startup_delay = min(startup_delay * 2, 30.0)
            except Exception as exc:
                logger.error(format_error("Rubika Bot Startup Error", exc, include_traceback=self._debug_enabled))
                raise
        if self._stop_event.is_set():
            return
        if not self.use_webhook and drop_pending_updates:
            skipped = await self._discard_pending_updates()
            _log(logging.INFO, "⏭️ Skipped %s pending Rubika update(s).", skipped)
        worker = asyncio.create_task(self._queue_worker())
        try:
            if self.use_webhook:
                if not webhook_path.startswith("/"):
                    raise ValueError("webhook_path must start with '/'.")
                try:
                    from fastapi import FastAPI, HTTPException, Request
                    import uvicorn
                except ImportError as exc:
                    raise RuntimeError("Webhook mode requires fastapi and uvicorn.") from exc

                app = FastAPI()
                endpoint_types = webhook_endpoint_types
                if endpoint_types is None:
                    endpoint_types = list(UpdateEndpointTypeEnum)
                normalized_types = []
                for item in endpoint_types:
                    kind = _enum_value(item)
                    if kind not in _ENDPOINT_PATHS:
                        raise ValueError(f"Unsupported Rubika endpoint type: {kind!r}.")
                    if kind not in normalized_types:
                        normalized_types.append(kind)

                for kind, suffix in _ENDPOINT_PATHS.items():
                    local_path = webhook_path.rstrip("/") + suffix

                    async def receive(request: Request, endpoint_kind=kind):
                        payload = await request.json()
                        if not isinstance(payload, dict):
                            raise HTTPException(status_code=400, detail="Expected a JSON object.")
                        await self.global_queue.put({
                            "__endpoint_type": endpoint_kind,
                            "payload": payload,
                        })
                        return {"status": "OK"}

                    app.add_api_route(local_path, receive, methods=["POST"])

                if webhook_url:
                    parsed = urlsplit(webhook_url)
                    if parsed.scheme != "https" or not parsed.netloc:
                        raise ValueError("webhook_url must be an absolute HTTPS URL.")
                    root = webhook_url.rstrip("/")
                    for kind in normalized_types:
                        full_url = root + webhook_path.rstrip("/") + _ENDPOINT_PATHS[kind]
                        await self.update_bot_endpoints(full_url, kind)

                server = uvicorn.Server(uvicorn.Config(
                    app, host=host, port=port, log_level="warning",
                    timeout_keep_alive=timeout,
                ))
                self._webhook_server = server
                await server.serve()
            else:
                self._poll_task = asyncio.create_task(self._poll(sleep=sleep))
                await self._stop_event.wait()
        finally:
            self._stop_event.set()
            worker.cancel()
            if self._poll_task:
                self._poll_task.cancel()
            await asyncio.gather(
                worker,
                *([self._poll_task] if self._poll_task else []),
                return_exceptions=True,
            )
            if self._tasks:
                await asyncio.gather(*tuple(self._tasks), return_exceptions=True)




    async def set_settings(self, can_join_groups=None, has_topics_enabled=None, allows_users_to_create_topics=None):

        raise NotImplementedError("Rubika Bot API does not document the set_settings operation.")

    async def set_name(self, name):

        raise NotImplementedError("Rubika Bot API does not document the set_name operation.")

    async def set_welcome_description(self, description=''):

        raise NotImplementedError("Rubika Bot API does not document the set_welcome_description operation.")

    async def set_description(self, short_description=''):

        raise NotImplementedError("Rubika Bot API does not document the set_description operation.")

    async def get_short_description(self):

        raise NotImplementedError("Rubika Bot API does not document the get_short_description operation.")

    async def set_profile(self, photo=None, is_local_file=True, *, file=None):

        raise NotImplementedError("Rubika Bot API does not document the set_profile operation.")

    async def remove_profile(self):

        raise NotImplementedError("Rubika Bot API does not document the remove_profile operation.")

    async def delete_webhook(self):

        raise NotImplementedError("Rubika Bot API does not document the delete_webhook operation.")

    async def get_webhook_info(self):

        raise NotImplementedError("Rubika Bot API does not document the get_webhook_info operation.")

    async def copy_message(self, from_chat_id, message_id, chat_id=None, reply_markup=None, message_thread_id=None):

        raise NotImplementedError("Rubika Bot API does not document the copy_message operation.")

    async def send_sticker(self, sticker=None, chat_id=None, reply_to_message_id=None, message_thread_id=None, emoji=None, is_local_file=False, *, file=None):

        raise NotImplementedError("Rubika Bot API does not document the send_sticker operation.")

    async def send_media_group(self, media, chat_id=None, reply_to_message_id=None):

        raise NotImplementedError("Rubika Bot API does not document the send_media_group operation.")

    async def send_action(self, action, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the send_action operation.")

    async def answer_callback_query(self, callback_id, text=None, show_alert=False):

        raise NotImplementedError("Rubika Bot API does not document the answer_callback_query operation.")

    async def ask_review(self, user_id, delay):

        raise NotImplementedError("Rubika Bot API does not document the ask_review operation.")

    async def restrict_member(self, user_id, chat_id=None, can_send_messages=None, can_send_audios=None, can_send_documents=None, can_send_photos=None, can_send_videos=None, can_send_video_notes=None, can_send_voice_notes=None, can_send_polls=None, can_send_other_messages=None, can_add_web_page_previews=None, can_change_info=None, can_invite_users=None, can_pin_messages=None, use_independent_chat_permissions=None, until_date=None):

        raise NotImplementedError("Rubika Bot API does not document the restrict_member operation.")

    async def promote_member(self, user_id, chat_id=None, can_change_info=None, can_post_messages=None, can_edit_messages=None, can_delete_messages=None, can_manage_video_chats=None, can_invite_users=None, can_restrict_members=None):

        raise NotImplementedError("Rubika Bot API does not document the promote_member operation.")

    async def set_chat_photo(self, file=None, chat_id=None, is_local_file=False, *, photo=None):

        raise NotImplementedError("Rubika Bot API does not document the set_chat_photo operation.")

    async def leave_chat(self, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the leave_chat operation.")

    async def get_chat_administrators(self, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the get_chat_administrators operation.")

    async def get_chat_member_count(self, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the get_chat_member_count operation.")

    async def get_chat_members_count(self, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the get_chat_members_count operation.")

    async def pin_message(self, message_id, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the pin_message operation.")

    async def unpin_message(self, message_id, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the unpin_message operation.")

    async def unpin_all_message(self, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the unpin_all_message operation.")

    async def set_chat_description(self, description, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the set_chat_description operation.")

    async def delete_chat_photo(self, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the delete_chat_photo operation.")

    async def create_invite_link(self):

        raise NotImplementedError("Rubika Bot API does not document the create_invite_link operation.")

    async def revoke_invite_link(self, invite_link, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the revoke_invite_link operation.")

    async def export_invite_link(self, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the export_invite_link operation.")

    async def send_invoice(self, title, description, payload, provider_token, prices, chat_id=None, photo_url=None, reply_to_message_id=None, message_thread_id=None):

        raise NotImplementedError("Rubika Bot API does not document the send_invoice operation.")

    async def create_invoice_link(self, title, description, payload, provider_token, prices):

        raise NotImplementedError("Rubika Bot API does not document the create_invoice_link operation.")

    async def answer_pre_checkout_query(self, pre_checkout_query_id, ok, error_message=None):

        raise NotImplementedError("Rubika Bot API does not document the answer_pre_checkout_query operation.")

    async def inquire_transaction(self, transaction_id):

        raise NotImplementedError("Rubika Bot API does not document the inquire_transaction operation.")

    async def create_referral_link(self, payload):

        raise NotImplementedError("Rubika Bot API does not document the create_referral_link operation.")

    async def create_new_sticker_set(self, user_id, name, title, sticker, sticker_format=None, sticker_type=None):

        raise NotImplementedError("Rubika Bot API does not document the create_new_sticker_set operation.")

    async def add_sticker_to_set(self, user_id, name, sticker):

        raise NotImplementedError("Rubika Bot API does not document the add_sticker_to_set operation.")

    async def upload_sticker_file(self, user_id, sticker):

        raise NotImplementedError("Rubika Bot API does not document the upload_sticker_file operation.")

    async def send_chat_action(self, action, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the send_chat_action operation.")

    async def promote_chat_member(self, user_id, chat_id=None, **permissions):

        raise NotImplementedError("Rubika Bot API does not document the promote_chat_member operation.")

    async def pin_chat_message(self, message_id, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the pin_chat_message operation.")

    async def unpin_chat_message(self, message_id=None, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the unpin_chat_message operation.")

    async def unpin_all_chat_messages(self, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the unpin_all_chat_messages operation.")

    async def create_chat_invite_link(self, chat_id=None, name=None, expire_date=None, member_limit=None, creates_join_request=None):

        raise NotImplementedError("Rubika Bot API does not document the create_chat_invite_link operation.")

    async def export_chat_invite_link(self, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the export_chat_invite_link operation.")

    async def revoke_chat_invite_link(self, invite_link, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the revoke_chat_invite_link operation.")

    async def set_chat_title(self, title, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the set_chat_title operation.")

    async def create_forum_topic(self, name, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the create_forum_topic operation.")

    async def edit_forum_topic(self, message_thread_id, chat_id=None, name=None):

        raise NotImplementedError("Rubika Bot API does not document the edit_forum_topic operation.")

    async def delete_forum_topic(self, message_thread_id, chat_id=None):

        raise NotImplementedError("Rubika Bot API does not document the delete_forum_topic operation.")

    async def get_my_commands(self):

        raise NotImplementedError("Rubika Bot API does not document the get_my_commands operation.")

    async def delete_my_commands(self):

        raise NotImplementedError("Rubika Bot API does not document the delete_my_commands operation.")

