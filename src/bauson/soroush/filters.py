"""Bauson-style filters restricted to Soroush Plus documented update fields."""
import inspect
import re
from typing import Callable, Union

from ..state import StateManager


def _command_targets_this_bot(update, token):
    if "@" not in token:
        return True
    target = token.rsplit("@", 1)[1]
    bot = getattr(update, "_bot", None)
    username = getattr(bot, "_bot_username", None)
    return bool(username and target.casefold() == username.casefold())


class filters:
    __slots__ = ()

    @staticmethod
    def text(pattern=None) -> Callable:
        if pattern is None:
            return lambda update: update.text is not None
        compiled = re.compile(pattern) if isinstance(pattern, str) else pattern
        return lambda update: bool(update.text and compiled.search(update.text))

    @staticmethod
    def caption(pattern=None):
        if pattern is None:
            return lambda update: update.caption is not None
        compiled = re.compile(pattern) if isinstance(pattern, str) else pattern
        return lambda update: bool(update.caption and compiled.search(update.caption))

    @staticmethod
    def private():
        return lambda update: update.chat_type == "private"

    @staticmethod
    def group():
        return lambda update: update.chat_type == "group"

    @staticmethod
    def channel():
        return lambda update: update.chat_type == "channel"

    @staticmethod
    def is_referral():
        def _filter(update):
            if update.text is None:
                return False
            parts = update.text.split(maxsplit=1)
            if not parts:
                return False
            token = parts[0]
            return (token.split("@", 1)[0].lower() == "/start"
                    and _command_targets_this_bot(update, token)
                    and len(parts) == 2 and bool(parts[1].strip()))
        return _filter

    @staticmethod
    def at_state(manager: StateManager, state: str = None):
        if not isinstance(manager, StateManager):
            raise TypeError("manager must be a StateManager instance.")

        async def _filter(update):
            if update.user_id is None:
                return False
            current = await manager.get_state_for(update)
            return current is not None if state is None else current == state
        return _filter

    @staticmethod
    def callback_query(button_data: str = None):
        def _filter(update):
            query = update.callback_query
            return query is not None and (button_data is None or query.data == button_data)
        return _filter

    @staticmethod
    def contact(phone_number: str = None):
        def _filter(update):
            return (update.contact is not None and
                    (phone_number is None or update.contact.phone_number == phone_number))
        return _filter

    @staticmethod
    def location():
        return lambda update: update.location is not None

    @staticmethod
    def forward():
        return lambda update: any((update.forward_date, update.forward_from,
                                   update.forward_from_chat, update.forward_from_message_id,
                                   update.forward_sender_name))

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
        return lambda update: update.reply_to_message is not None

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
    def entity():
        return lambda update: bool(update.entities)

    @staticmethod
    def equals(text: str):
        return lambda update: update.text == text

    @staticmethod
    def user_id(id: Union[str, int]):
        if not str(id).isdigit():
            raise ValueError("user_id filter requires a numeric ID.")
        expected = int(id)
        return lambda update: update.user_id is not None and int(update.user_id) == expected

    @staticmethod
    def chat_id(id: Union[str, int]):
        if not re.fullmatch(r"-?\d+", str(id)):
            raise ValueError("chat_id filter requires a numeric ID.")
        expected = int(id)
        return lambda update: update.chat_id is not None and int(update.chat_id) == expected

    @staticmethod
    def command(command: str = None):
        if command is not None:
            if not isinstance(command, str):
                raise TypeError("command must be a string or None.")
            if command.startswith("/"):
                raise ValueError("Remove '/' from the beginning of the command name.")

        def _filter(update):
            if update.text is None:
                return False
            parts = str(update.text).split(maxsplit=1)
            if not parts:
                return False
            token = parts[0]
            received = token.split("@", 1)[0]
            if not _command_targets_this_bot(update, token):
                return False
            return received.startswith("/") if command is None else received == f"/{command}"
        return _filter


class Filter:
    __slots__ = ("_func", "is_async")

    def __init__(self, func):
        if not callable(func):
            raise TypeError("Filter requires a callable.")
        self._func = func
        self.is_async = inspect.iscoroutinefunction(func)

    def __call__(self, update):
        return self._func(update)

    def __and__(self, other):
        if not isinstance(other, Filter):
            return NotImplemented

        def combined(update):
            left = self(update)
            if inspect.isawaitable(left):
                async def evaluate_left():
                    resolved_left = await left
                    if not resolved_left:
                        return False
                    right = other(update)
                    if inspect.isawaitable(right):
                        right = await right
                    return bool(right)
                return evaluate_left()
            if not left:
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
                    resolved_left = await left
                    if resolved_left:
                        return True
                    right = other(update)
                    if inspect.isawaitable(right):
                        right = await right
                    return bool(right)
                return evaluate_left()
            if left:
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
    return staticmethod(wrapped_factory)


for _name, _descriptor in tuple(vars(filters).items()):
    if isinstance(_descriptor, staticmethod):
        setattr(filters, _name, _wrap_filter_factory(_descriptor.__func__))
