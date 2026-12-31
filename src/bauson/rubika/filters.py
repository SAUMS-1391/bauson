"""Composable Rubika filters using the same API style as Bauson Bale."""
from __future__ import annotations

import inspect
import re
from typing import Callable

from ..state import StateManager


def _command_targets_this_bot(update, token):
    if "@" not in token:
        return True
    target = token.rsplit("@", 1)[1]
    bot = getattr(update, "_bot", None)
    username = getattr(bot, "_bot_username", None)
    return bool(username and target.casefold() == str(username).lstrip("@").casefold())


def _value(value):
    return getattr(value, "value", value)


class filters:
    """Factories for sync and async filters; names shared with Bale stay exact."""
    __slots__ = ()

    @staticmethod
    def text(pattern=None) -> Callable:
        if pattern is None:
            return lambda update: update.text is not None
        compiled = re.compile(pattern) if isinstance(pattern, str) else pattern
        return lambda update: bool(update.text is not None and compiled.search(str(update.text)))

    @staticmethod
    def caption(pattern=None):
        if pattern is None:
            return lambda update: update.caption is not None
        compiled = re.compile(pattern) if isinstance(pattern, str) else pattern
        return lambda update: bool(update.caption is not None and compiled.search(str(update.caption)))

    @staticmethod
    def private():
        async def check(update):
            chat_type = _value(getattr(update, "chat_type", None))
            if chat_type is not None:
                return chat_type in ("User", "user", "private")
            if update._bot is None or update.chat_id is None:
                return False
            cache = getattr(update._bot, "_chat_type_cache", {})
            kind = cache.get(str(update.chat_id))
            if kind is None:
                chat = await update._bot.get_chat(update.chat_id)
                kind = _value(getattr(chat, "chat_type", None))
                cache[str(update.chat_id)] = kind
            return kind in ("User", "user", "private")
        return check

    @staticmethod
    def group():
        async def check(update):
            chat_type = _value(getattr(update, "chat_type", None))
            if chat_type is not None:
                return chat_type in ("Group", "group")
            if update._bot is None or update.chat_id is None:
                return False
            cache = getattr(update._bot, "_chat_type_cache", {})
            kind = cache.get(str(update.chat_id))
            if kind is None:
                chat = await update._bot.get_chat(update.chat_id)
                kind = _value(getattr(chat, "chat_type", None))
                cache[str(update.chat_id)] = kind
            return kind in ("Group", "group")
        return check

    @staticmethod
    def channel():
        async def check(update):
            chat_type = _value(getattr(update, "chat_type", None))
            if chat_type is not None:
                return chat_type in ("Channel", "channel")
            if update._bot is None or update.chat_id is None:
                return False
            cache = getattr(update._bot, "_chat_type_cache", {})
            kind = cache.get(str(update.chat_id))
            if kind is None:
                chat = await update._bot.get_chat(update.chat_id)
                kind = _value(getattr(chat, "chat_type", None))
                cache[str(update.chat_id)] = kind
            return kind in ("Channel", "channel")
        return check

    @staticmethod
    def is_referral():
        def check(update):
            aux_data = getattr(update, "aux_data", None)
            start_id = getattr(aux_data, "start_id", None) if aux_data else None
            return start_id is not None and str(start_id) != ""
        return check

    @staticmethod
    def at_state(manager: StateManager, state=None):
        if not isinstance(manager, StateManager):
            raise TypeError("manager must be a StateManager instance.")

        async def check(update):
            if update.user_id is None:
                return False
            current_state = await manager.get_state_for(update)
            return current_state is not None if state is None else current_state == state
        return check

    @staticmethod
    def callback_query(button_data=None):
        def check(update):
            query = getattr(update, "callback_query", None)
            if query is None:
                return False
            return button_data is None or str(query.data) == str(button_data)
        return check

    @staticmethod
    def contact(phone_number=None):
        def check(update):
            contact = getattr(update, "contact", None)
            if contact is None:
                return False
            if phone_number is None:
                return True
            return getattr(contact, "phone_number", None) == phone_number
        return check

    @staticmethod
    def location():
        return lambda update: update.location is not None

    @staticmethod
    def forward():
        return lambda update: update.forwarded_from is not None

    @staticmethod
    def document():
        return lambda update: update.document is not None

    @staticmethod
    def audio():
        return lambda update: update.audio is not None

    @staticmethod
    def regex(pattern):
        return filters.text(pattern)

    @staticmethod
    def photo():
        return lambda update: update.photo is not None

    @staticmethod
    def reply():
        return lambda update: update.reply_to_message_id is not None

    @staticmethod
    def voice():
        return lambda update: update.voice is not None

    @staticmethod
    def animation():
        return lambda update: update.animation is not None

    @staticmethod
    def video():
        return lambda update: update.video is not None

    @staticmethod
    def sticker():
        return lambda update: update.sticker is not None

    @staticmethod
    def equals(text):
        return lambda update: update.text == text

    @staticmethod
    def user_id(id):
        expected = str(id)
        return lambda update: update.user_id is not None and str(update.user_id) == expected

    @staticmethod
    def chat_id(id):
        expected = str(id)
        return lambda update: update.chat_id is not None and str(update.chat_id) == expected

    @staticmethod
    def command(command=None):
        if command is not None:
            if not isinstance(command, str):
                raise TypeError("command must be a string or None.")
            if command.startswith("/"):
                raise ValueError("Remove '/' from the beginning of the command name.")

        def check(update):
            if not isinstance(update.text, str):
                return False
            parts = update.text.split(maxsplit=1)
            if not parts:
                return False
            token = parts[0]
            received = token.split("@", 1)[0]
            if not _command_targets_this_bot(update, token):
                return False
            if command is None:
                return received.startswith("/")
            return received == "/" + command
        return check

    @staticmethod
    def is_joined(*chat_ids):
        if not chat_ids:
            raise ValueError("The 'is_joined' filter requires at least one chat ID.")
        async def check(update):
            if update.user_id is None or update._bot is None:
                return False
            results = await __import__("asyncio").gather(
                *(update._bot.get_chat_member(user_id=update.user_id, chat_id=chat_id) for chat_id in chat_ids),
                return_exceptions=True,
            )
            for result in results:
                if isinstance(result, __import__("asyncio").CancelledError):
                    raise result
                if isinstance(result, Exception):
                    return False
                status = str(_value(getattr(result, "status", ""))).casefold()
                if status in {"left", "kicked", "banned", "not_member", "notmember", "removed"}:
                    return False
                if getattr(result, "user_id", None) is None:
                    return False
            return True
        return check

    @staticmethod
    def not_is_joined(*chat_ids):
        if not chat_ids:
            raise ValueError("The 'not_is_joined' filter requires at least one chat ID.")
        async def check(update):
            return not await filters.is_joined(*chat_ids)(update)
        return check

    @staticmethod
    def is_member(*chat_ids):
        return filters.is_joined(*chat_ids)

    @staticmethod
    def is_admin(*chat_ids):
        if not chat_ids:
            raise ValueError("The 'is_admin' filter requires at least one chat ID.")
        async def check(update):
            if update.user_id is None or update._bot is None:
                return False
            results = await __import__("asyncio").gather(
                *(update._bot.get_chat_member(user_id=update.user_id, chat_id=chat_id) for chat_id in chat_ids),
                return_exceptions=True,
            )
            for result in results:
                if isinstance(result, __import__("asyncio").CancelledError):
                    raise result
                if isinstance(result, Exception):
                    return False
                status = str(_value(getattr(result, "status", ""))).casefold()
                access = {_value(item) for item in (getattr(result, "access_list", None) or [])}
                if status not in {"admin", "administrator", "creator", "owner"} and not access.intersection({"BanMember", "EditAllMessages", "DeleteGlobalAllMessages"}):
                    return False
            return True
        return check

    @staticmethod
    def is_creator(*chat_ids):
        if not chat_ids:
            raise ValueError("The 'is_creator' filter requires at least one chat ID.")
        async def check(update):
            if update.user_id is None or update._bot is None:
                return False
            results = await __import__("asyncio").gather(
                *(update._bot.get_chat_member(user_id=update.user_id, chat_id=chat_id) for chat_id in chat_ids),
                return_exceptions=True,
            )
            for result in results:
                if isinstance(result, Exception):
                    return False
                if str(_value(getattr(result, "status", ""))).casefold() not in {"creator", "owner"}:
                    return False
            return True
        return check

    @staticmethod
    def is_restricted(*chat_ids):
        if not chat_ids:
            raise ValueError("The 'is_restricted' filter requires at least one chat ID.")
        async def check(update):
            if update.user_id is None or update._bot is None:
                return False
            results = await __import__("asyncio").gather(
                *(update._bot.get_chat_member(user_id=update.user_id, chat_id=chat_id) for chat_id in chat_ids),
                return_exceptions=True,
            )
            for result in results:
                if isinstance(result, Exception):
                    return False
                if str(_value(getattr(result, "status", ""))).casefold() != "restricted":
                    return False
            return True
        return check

    @staticmethod
    def new_member():
        raise NotImplementedError("Rubika Bot API does not provide a user new-member update equivalent.")

    @staticmethod
    def left_member():
        raise NotImplementedError("Rubika Bot API does not provide a user left-member update equivalent.")

    @staticmethod
    def pre_checkout_query():
        raise NotImplementedError("Rubika Bot API does not provide Bale's pre_checkout_query update.")

    @staticmethod
    def successful_payment():
        raise NotImplementedError("Rubika Bot API does not provide Bale's successful_payment update.")

    @staticmethod
    def invoice():
        raise NotImplementedError("Rubika Bot API does not provide Bale's invoice update.")

    @staticmethod
    def entity(*args, **kwargs):
        raise NotImplementedError("Rubika uses message metadata rather than Bale message entities; use metadata models.")



    @staticmethod
    def inline_query():
        return lambda update: update.inline_query is not None

    @staticmethod
    def inline_message():
        return lambda update: update.inline_message is not None

    @staticmethod
    def file():
        return lambda update: update.file is not None

    @staticmethod
    def endpoint(endpoint_type):
        expected = _value(endpoint_type)
        return lambda update: update.endpoint_type == expected

    @staticmethod
    def selection_item():
        return lambda update: update.selection_item is not None

    @staticmethod
    def selection_search():
        return lambda update: update.selection_search is not None

    @staticmethod
    def event(event_type=None):
        def check(update):
            event = getattr(update, "event_data", None)
            if event is None:
                return False
            if event_type is None:
                return True
            return _value(getattr(event, "type", None)) == _value(event_type)
        return check

    @staticmethod
    def new_message():
        return lambda update: _value(getattr(update, "type", None)) == "NewMessage"

    @staticmethod
    def edited_message():
        return lambda update: _value(getattr(update, "type", None)) == "UpdatedMessage"

    @staticmethod
    def removed_message():
        return lambda update: _value(getattr(update, "type", None)) == "RemovedMessage"

    @staticmethod
    def started():
        return lambda update: _value(getattr(update, "type", None)) == "StartedBot"

    @staticmethod
    def stopped():
        return lambda update: _value(getattr(update, "type", None)) == "StoppedBot"

    @staticmethod
    def updated_payment():
        return lambda update: update.updated_payment is not None

    @staticmethod
    def bot_joined():
        return lambda update: update.event_data is not None and _value(update.event_data.type) == "BotJoined"

    @staticmethod
    def bot_removed():
        return lambda update: update.event_data is not None and _value(update.event_data.type) == "BotRemoved"

    @staticmethod
    def bot_permissions_changed():
        return lambda update: update.event_data is not None and _value(update.event_data.type) == "BotPermissionsChanged"


class Filter:
    __slots__ = ("_func", "is_async")

    def __init__(self, func):
        if not callable(func):
            raise TypeError("Filter requires a callable.")
        self._func = func
        self.is_async = inspect.iscoroutinefunction(func)

    def __call__(self, update):
        return self._func(update)

    @staticmethod
    async def _evaluate_async(filter_obj, update):
        result = filter_obj(update)
        if inspect.isawaitable(result):
            result = await result
        return bool(result)

    def __and__(self, other):
        if not isinstance(other, Filter):
            return NotImplemented

        def combined(update):
            left = self(update)
            if inspect.isawaitable(left):
                async def evaluate_left():
                    if not bool(await left):
                        return False
                    right = other(update)
                    if inspect.isawaitable(right):
                        right = await right
                    return bool(right)
                return evaluate_left()
            if not bool(left):
                return False
            right = other(update)
            if inspect.isawaitable(right):
                async def evaluate_right():
                    return bool(await right)
                return evaluate_right()
            return bool(right)

        result = Filter(combined)
        result.is_async = self.is_async or other.is_async
        return result

    def __or__(self, other):
        if not isinstance(other, Filter):
            return NotImplemented

        def combined(update):
            left = self(update)
            if inspect.isawaitable(left):
                async def evaluate_left():
                    if bool(await left):
                        return True
                    right = other(update)
                    if inspect.isawaitable(right):
                        right = await right
                    return bool(right)
                return evaluate_left()
            if bool(left):
                return True
            right = other(update)
            if inspect.isawaitable(right):
                async def evaluate_right():
                    return bool(await right)
                return evaluate_right()
            return bool(right)

        result = Filter(combined)
        result.is_async = self.is_async or other.is_async
        return result

    def __invert__(self):
        def inverted(update):
            value = self(update)
            if inspect.isawaitable(value):
                async def evaluate():
                    return not bool(await value)
                return evaluate()
            return not bool(value)

        result = Filter(inverted)
        result.is_async = self.is_async
        return result

    def __repr__(self):
        return f"<Filter {'async' if self.is_async else 'sync'}>"


def _wrap_filter_factory(factory):
    def wrapped_factory(*args, **kwargs):
        result = factory(*args, **kwargs)
        return result if isinstance(result, Filter) else Filter(result)
    wrapped_factory.__name__ = getattr(factory, "__name__", "filter")
    wrapped_factory.__doc__ = getattr(factory, "__doc__", None)
    return wrapped_factory


for _name, _descriptor in tuple(vars(filters).items()):
    if isinstance(_descriptor, staticmethod):
        setattr(filters, _name, staticmethod(_wrap_filter_factory(_descriptor.__func__)))
