"""Typed models for the official Rubika Bot API, plus Bauson response helpers."""
from __future__ import annotations

import json
from typing import Any, Type

from .enums import (
    ChatTypeEnum, ForwardedFromEnum, PollStatusEnum, ButtonSelectionTypeEnum,
    ButtonSelectionSearchEnum, ButtonSelectionGetEnum, ButtonCalendarTypeEnum,
    ButtonTextboxTypeKeypadEnum, ButtonTextboxTypeLineEnum,
    ButtonLocationTypeEnum, ButtonTypeEnum, MessageSenderEnum,
    UpdateTypeEnum, EventTypeEnum, EventJoinTypeEnum, EnumChatAccess,
    MetadataTypeEnum, UpdateEndpointTypeEnum, LiveLocationStatusEnum, PaymentStatusEnum,
)


def _plain(value: Any):
    if hasattr(value, "to_dict"):
        return value.to_dict()
    if isinstance(value, dict):
        return {key: _plain(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    return getattr(value, "value", value)


def _as_model(value, model):
    return model(value) if isinstance(value, dict) else None


def _as_models(value, model):
    if not isinstance(value, (list, tuple)):
        return []
    return [model(item) if isinstance(item, dict) else item for item in value]


def _as_enum(value, enum_type):

    if value is None or isinstance(value, enum_type):
        return value
    try:
        return enum_type(value)
    except (TypeError, ValueError):
        return value


def _as_enums(value, enum_type):
    if not isinstance(value, (list, tuple)):
        return []
    return [_as_enum(item, enum_type) for item in value]


class _Object:
    """Flexible response object that retains unknown API fields."""
    def __init__(self, data=None, **kwargs):
        raw = dict(data) if isinstance(data, dict) else {}
        raw.update(kwargs)
        object.__setattr__(self, "_raw", raw)

    def __getattr__(self, name):
        raw = object.__getattribute__(self, "_raw")
        if name in raw:
            return raw[name]
        raise AttributeError(name)

    def __getitem__(self, key):
        return self._raw[key]

    def __contains__(self, key):
        return key in self._raw

    def get(self, key, default=None):
        return self._raw.get(key, default)

    def keys(self):
        return self._raw.keys()

    def items(self):
        return self._raw.items()

    def to_dict(self):
        return _plain(self._raw)

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=4)

    __repr__ = __str__



class User(_Object):
    """User identity exposed in the same role as Bale's User model."""
    @property
    def id(self):
        return self._raw.get("user_id") or self._raw.get("id")


class Chat(_Object):
    """Chat fields: chat_id, chat_type, user_id, first_name, last_name,
    title and username.
    """
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "chat_type", _as_enum(self._raw.get("chat_type"), ChatTypeEnum))

    @property
    def id(self):
        return self._raw.get("chat_id") or self._raw.get("id")

    @property
    def type(self):
        return self.chat_type


class File(_Object):
    """File fields: file_id, file_name and size."""


class PaymentStatus(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "status", _as_enum(self._raw.get("status"), PaymentStatusEnum))


class ForwardedFrom(_Object):
    """Original-message information for forwarded messages."""
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "type_from", _as_enum(self._raw.get("type_from"), ForwardedFromEnum))


class ForwardOrigin(ForwardedFrom):
    """Bale-compatible name for Rubika's forwarded-from model."""


class MessageTextUpdate(_Object):
    """Text replacement data associated with an InlineKeypad interaction."""


class Bot(_Object):
    """Bot profile returned by getMe."""
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "avatar", _as_model(self._raw.get("avatar"), File))


class BotCommand(_Object):
    """Command definition used by setCommands."""


class Sticker(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "file", _as_model(self._raw.get("file"), File))


class ContactMessage(_Object):
    pass


class Contact(ContactMessage):
    """Bale-compatible model name for Rubika's ContactMessage payload."""


class PollStatus(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "state", _as_enum(self._raw.get("state"), PollStatusEnum))


class Poll(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "poll_status", _as_model(self._raw.get("poll_status"), PollStatus))


class Location(_Object):
    pass


class LiveLocation(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "current_location", _as_model(self._raw.get("current_location"), Location))
        object.__setattr__(self, "status", _as_enum(self._raw.get("status"), LiveLocationStatusEnum))


class ButtonSelectionItem(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "type", _as_enum(self._raw.get("type"), ButtonSelectionTypeEnum))


class ButtonSelection(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "search_type", _as_enum(self._raw.get("search_type"), ButtonSelectionSearchEnum))
        object.__setattr__(self, "get_type", _as_enum(self._raw.get("get_type"), ButtonSelectionGetEnum))
        object.__setattr__(self, "items", _as_models(self._raw.get("items"), ButtonSelectionItem))


class ButtonCalendar(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "type", _as_enum(self._raw.get("type"), ButtonCalendarTypeEnum))


class ButtonNumberPicker(_Object):
    pass


class ButtonStringPicker(_Object):
    pass


class ButtonTextbox(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "type_line", _as_enum(self._raw.get("type_line"), ButtonTextboxTypeLineEnum))
        object.__setattr__(self, "type_keypad", _as_enum(self._raw.get("type_keypad"), ButtonTextboxTypeKeypadEnum))


class ButtonLocation(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "type", _as_enum(self._raw.get("type"), ButtonLocationTypeEnum))
        object.__setattr__(self, "default_pointer_location", _as_model(self._raw.get("default_pointer_location"), Location))
        object.__setattr__(self, "default_map_location", _as_model(self._raw.get("default_map_location"), Location))


class AuxData(_Object):
    pass


class KeyboardButton(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        nested = {
            "button_selection": ButtonSelection,
            "button_calendar": ButtonCalendar,
            "button_number_picker": ButtonNumberPicker,
            "button_string_picker": ButtonStringPicker,
            "button_location": ButtonLocation,
            "button_textbox": ButtonTextbox,
        }
        for field, cls in nested.items():
            object.__setattr__(self, field, _as_model(self._raw.get(field), cls))
        object.__setattr__(self, "type", _as_enum(self._raw.get("type"), ButtonTypeEnum))


class KeypadRow(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "buttons", _as_models(self._raw.get("buttons"), KeyboardButton))


class Keypad(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "rows", _as_models(self._raw.get("rows"), KeypadRow))


class MessageKeypadUpdate(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "inline_keypad", _as_model(self._raw.get("inline_keypad"), Keypad))


class Message(_Object):
    """Rubika message model with Bale-style convenience properties."""
    def __init__(self, data=None, bot=None, **kwargs):
        super().__init__(data, **kwargs)
        raw = self._raw
        nested = {
            "aux_data": AuxData,
            "file": File,
            "forwarded_from": ForwardedFrom,
            "location": Location,
            "sticker": Sticker,
            "contact_message": ContactMessage,
            "poll": Poll,
            "live_location": LiveLocation,
        }
        for field, cls in nested.items():
            object.__setattr__(self, field, _as_model(raw.get(field), cls))
        object.__setattr__(self, "metadata", _as_model(raw.get("metadata"), Metadata))
        object.__setattr__(self, "sender_type", _as_enum(raw.get("sender_type"), MessageSenderEnum))
        object.__setattr__(self, "_bot", bot)
        sender_id = raw.get("sender_id")
        object.__setattr__(self, "author", User({"user_id": sender_id}) if sender_id is not None else None)
        object.__setattr__(self, "chat", Chat({
            "chat_id": raw.get("chat_id"),
            "chat_type": raw.get("chat_type"),
        }))

    @property
    def caption(self):

        return self._raw.get("text") if self._raw.get("file") is not None else None

    @property
    def chat_id(self):
        return self._raw.get("chat_id")

    @property
    def user_id(self):
        return self._raw.get("sender_id")

    @property
    def chat_type(self):
        return self._raw.get("chat_type")

    @property
    def message_id(self):
        return self._raw.get("message_id")

    @property
    def reply_to_message(self):

        return self._raw.get("reply_to_message")


class ReplyMessage(Message):
    """Bale-compatible name for a message used as a reply target."""


class CallbackMessage(Message):
    """Bale-compatible name for the message attached to a callback query."""


class CallbackQuery(_Object):
    """Bauson-style callback query normalized from Rubika inline-message updates."""
    def __init__(self, data=None, bot=None, **kwargs):
        super().__init__(data, **kwargs)
        raw = self._raw
        inline_raw = raw.get("inline_message") if isinstance(raw.get("inline_message"), dict) else raw
        aux = inline_raw.get("aux_data") if isinstance(inline_raw, dict) else None
        aux = aux if isinstance(aux, dict) else {}
        message = CallbackMessage(inline_raw, bot=bot) if isinstance(inline_raw, dict) else None
        sender_id = inline_raw.get("sender_id") if isinstance(inline_raw, dict) else None
        object.__setattr__(self, "id", raw.get("query_id") or raw.get("id") or inline_raw.get("message_id"))
        object.__setattr__(self, "data", aux.get("button_id") or raw.get("button_id"))
        object.__setattr__(self, "from_user", User({"user_id": sender_id}) if sender_id is not None else None)
        object.__setattr__(self, "author", self.from_user)
        object.__setattr__(self, "message", message)
        object.__setattr__(self, "chat_instance", inline_raw.get("chat_id") if isinstance(inline_raw, dict) else None)
        object.__setattr__(self, "inline_message", InlineMessage(inline_raw) if isinstance(inline_raw, dict) else None)


class InlineQuery(_Object):
    """Raw documented ReceiveQuery payload with dynamic field access.

    Rubika's reference lists the endpoint but does not fully specify its body;
    unknown fields are deliberately retained instead of being guessed.
    """
    pass


class Event(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "type", _as_enum(self._raw.get("type"), EventTypeEnum))
        object.__setattr__(self, "join_type", _as_enum(self._raw.get("join_type"), EventJoinTypeEnum))
        object.__setattr__(self, "access_list", _as_enums(self._raw.get("access_list"), EnumChatAccess))


class EventData(Event):
    """Bauson name for Rubika's event_data update payload."""


class ChatMember(_Object):
    """Rubika chat-member information model."""
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "access_list", _as_enums(self._raw.get("access_list"), EnumChatAccess))


class Update(_Object):
    """Unified Bauson Update for all Rubika webhook endpoint types."""
    def __init__(self, data=None, instance=None, endpoint_type=None, **kwargs):
        if isinstance(data, dict) and isinstance(data.get("update"), dict):
            data = data["update"]
        raw = dict(data) if isinstance(data, dict) else {}
        if endpoint_type is None:
            endpoint_type = raw.pop("__endpoint_type", None)
        else:
            raw.pop("__endpoint_type", None)
        super().__init__(raw, **kwargs)
        object.__setattr__(self, "_bot", instance)
        endpoint_value = getattr(endpoint_type, "value", endpoint_type)
        object.__setattr__(self, "endpoint_type", endpoint_value)



        inline_raw = raw.get("inline_message") if isinstance(raw.get("inline_message"), dict) else None
        if endpoint_value == UpdateEndpointTypeEnum.ReceiveInlineMessage.value and inline_raw is None:
            inline_raw = raw
        is_inline_endpoint = endpoint_value == UpdateEndpointTypeEnum.ReceiveInlineMessage.value
        message_raw = raw.get("new_message") or raw.get("updated_message")
        if not isinstance(message_raw, dict) and inline_raw is not None:
            message_raw = inline_raw

        new_message = _as_model(raw.get("new_message"), lambda value: Message(value, bot=instance))
        updated_message = _as_model(raw.get("updated_message"), lambda value: Message(value, bot=instance))
        if new_message is None and updated_message is None and isinstance(message_raw, dict):
            new_message = Message(message_raw, bot=instance)
        message = new_message or updated_message



        reply_message = ReplyMessage(message.to_dict(), bot=instance) if message is not None else None
        edited_reply_message = (
            ReplyMessage(updated_message.to_dict(), bot=instance)
            if updated_message is not None else None
        )
        event_data = _as_model(raw.get("event_data"), EventData)
        updated_payment = _as_model(raw.get("updated_payment"), PaymentStatus)
        inline_message = InlineMessage(inline_raw) if inline_raw is not None else None

        callback_query = None
        inline_aux = (inline_raw or {}).get("aux_data") if inline_raw is not None else None
        inline_button_id = inline_aux.get("button_id") if isinstance(inline_aux, dict) else None
        if is_inline_endpoint and inline_button_id is not None:
            callback_query = CallbackQuery(inline_raw or raw, bot=instance)
        elif message is not None and getattr(message.aux_data, "button_id", None) is not None:
            callback_query = CallbackQuery(message.to_dict(), bot=instance)

        inline_query = InlineQuery(raw) if endpoint_value == UpdateEndpointTypeEnum.ReceiveQuery.value else None
        selection_item = _Object(raw) if endpoint_value == UpdateEndpointTypeEnum.GetSelectionItem.value else None
        selection_search = _Object(raw) if endpoint_value == UpdateEndpointTypeEnum.SearchSelectionItems.value else None

        object.__setattr__(self, "type", _as_enum(raw.get("type"), UpdateTypeEnum))
        object.__setattr__(self, "new_message", new_message)
        object.__setattr__(self, "updated_message", updated_message)
        object.__setattr__(self, "event_data", event_data)
        object.__setattr__(self, "updated_payment", updated_payment)
        object.__setattr__(self, "message", reply_message)
        object.__setattr__(self, "edited_message", edited_reply_message)
        object.__setattr__(self, "inline_message", inline_message)
        object.__setattr__(self, "callback_query", callback_query)
        object.__setattr__(self, "inline_query", inline_query)
        object.__setattr__(self, "selection_item", selection_item)
        object.__setattr__(self, "selection_search", selection_search)

        chat_id = getattr(message, "chat_id", None) if message else None
        user_id = getattr(message, "user_id", None) if message else None
        if inline_raw is not None:
            chat_id = chat_id or inline_raw.get("chat_id")
            user_id = user_id or inline_raw.get("sender_id")
        chat_id = chat_id if chat_id is not None else raw.get("chat_id")
        user_id = user_id if user_id is not None else raw.get("user_id", raw.get("sender_id"))
        chat_type = getattr(message, "chat_type", None) if message else None
        chat_type = chat_type if chat_type is not None else raw.get("chat_type")
        object.__setattr__(self, "message_id", getattr(message, "message_id", None) if message else raw.get("removed_message_id"))
        object.__setattr__(self, "text", getattr(message, "text", None) if message else raw.get("text"))
        object.__setattr__(self, "caption", getattr(message, "caption", None) if message else None)
        object.__setattr__(self, "user_id", user_id)
        object.__setattr__(self, "sender_id", user_id)
        object.__setattr__(self, "sender_type", getattr(message, "sender_type", None) if message else raw.get("sender_type"))
        object.__setattr__(self, "chat_id", chat_id)
        object.__setattr__(self, "chat_type", _as_enum(chat_type, ChatTypeEnum))
        object.__setattr__(self, "author", getattr(message, "author", None) if message else (User({"user_id": user_id}) if user_id is not None else None))
        chat_data = message.chat.to_dict() if message is not None and getattr(message, "chat", None) is not None else {}
        if chat_id is not None:
            chat_data.setdefault("chat_id", chat_id)
        if chat_type is not None:
            chat_data.setdefault("chat_type", chat_type)
        object.__setattr__(self, "chat", Chat(chat_data))
        object.__setattr__(self, "date", getattr(message, "time", None) if message else raw.get("time"))
        object.__setattr__(self, "time", getattr(message, "time", None) if message else raw.get("time"))
        object.__setattr__(self, "is_edited", getattr(message, "is_edited", None) if message else None)
        object.__setattr__(self, "aux_data", getattr(message, "aux_data", None) if message else (inline_message.aux_data if inline_message else None))
        object.__setattr__(self, "metadata", getattr(message, "metadata", None) if message else None)
        object.__setattr__(self, "file", getattr(message, "file", None) if message else (inline_message.file if inline_message else None))
        object.__setattr__(self, "location", getattr(message, "location", None) if message else (inline_message.location if inline_message else None))
        contact_data = getattr(message, "contact_message", None) if message else None
        object.__setattr__(self, "contact", Contact(contact_data.to_dict()) if contact_data is not None else None)
        object.__setattr__(self, "sticker", getattr(message, "sticker", None) if message else None)
        object.__setattr__(self, "poll", getattr(message, "poll", None) if message else None)
        object.__setattr__(self, "live_location", getattr(message, "live_location", None) if message else None)
        object.__setattr__(self, "forwarded_from", getattr(message, "forwarded_from", None) if message else None)
        object.__setattr__(self, "forward_origin", getattr(message, "forwarded_from", None) if message else None)
        object.__setattr__(self, "reply_to_message_id", getattr(message, "reply_to_message_id", None) if message else None)
        object.__setattr__(self, "reply_to_message", getattr(message, "reply_to_message", None) if message else None)

    @property
    def document(self):
        file = self.file
        if file is None:
            return None
        return file if self._file_suffix() not in {"jpg", "jpeg", "png", "webp", "gif", "mp4", "mp3"} else None

    @property
    def photo(self):
        return self.file if self._file_suffix() in {"jpg", "jpeg", "png", "webp"} else None

    @property
    def image(self):
        return self.photo

    @property
    def video(self):
        return self.file if self._file_suffix() == "mp4" else None

    @property
    def audio(self):
        return self.file if self._file_suffix() == "mp3" else None

    @property
    def voice(self):
        return self.audio

    @property
    def animation(self):
        return self.file if self._file_suffix() == "gif" else None

    @property
    def entities(self):

        return None

    @property
    def caption_entities(self):
        return None

    def _file_suffix(self):
        filename = getattr(self.file, "file_name", "") if self.file else ""
        return str(filename).lower().rsplit(".", 1)[-1] if "." in str(filename) else ""

    def __getattr__(self, name):


        raw = object.__getattribute__(self, "_raw")
        for key in ("new_message", "updated_message"):
            message_data = raw.get(key) or {}
            if isinstance(message_data, dict) and name in message_data:
                return message_data[name]
        if name in raw:
            return raw[name]
        raise AttributeError(name)


class InlineMessage(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        raw = self._raw
        object.__setattr__(self, "sender_id", raw.get("sender_id"))
        object.__setattr__(self, "user_id", raw.get("sender_id"))
        object.__setattr__(self, "file", _as_model(raw.get("file"), File))
        object.__setattr__(self, "location", _as_model(raw.get("location"), Location))
        object.__setattr__(self, "aux_data", _as_model(raw.get("aux_data"), AuxData))
        object.__setattr__(self, "message_text_update", _as_model(raw.get("message_text_update"), MessageTextUpdate))
        object.__setattr__(self, "message_keypad_update", _as_model(raw.get("message_keypad_update"), MessageKeypadUpdate))

    @property
    def button_id(self):
        return getattr(self.aux_data, "button_id", None) if self.aux_data else None

    @property
    def chat_id(self):
        return self._raw.get("chat_id")

    @property
    def message_id(self):
        return self._raw.get("message_id")


class MetadataPart(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "type", _as_enum(self._raw.get("type"), MetadataTypeEnum))


class Metadata(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "meta_data_parts", _as_models(self._raw.get("meta_data_parts"), MetadataPart))



class ApiResponse(_Object):
    @property
    def ok(self):
        return self._raw.get("status", "OK") == "OK"

    @property
    def description(self):
        return self._raw.get("status_det")


class MessageId(_Object):
    @property
    def message_id(self):
        return self._raw.get("message_id") or self._raw.get("new_message_id")


class MessageResponse(MessageId):
    """Bale-compatible response name for Rubika's message_id result."""


class SendMediaResult(MessageId):
    """Bale-compatible response name for Rubika sendFile results."""


class EditedMessage(MessageId):
    """Bale-compatible response name for Rubika edit operation results."""


class UpdatesPage(_Object):
    def __init__(self, data=None, bot=None):
        super().__init__(data)
        raw_updates = self._raw.get("updates", [])
        object.__setattr__(self, "updates", [Update(item, bot) for item in raw_updates if isinstance(item, dict)])
        object.__setattr__(self, "next_offset_id", self._raw.get("next_offset_id"))


class _BotTextInfo(_Object):
    """Bale-compatible wrapper for bot profile text values."""
    @property
    def value(self):
        return self._raw.get("value")


class BotName(_BotTextInfo):
    pass


class BotDescription(_BotTextInfo):
    pass


class BotShortDescription(_BotTextInfo):
    pass


class GetMeResponse(_Object):
    def __init__(self, data=None):
        super().__init__(data)
        raw_bot = self._raw.get("bot")
        object.__setattr__(self, "bot", Bot(raw_bot) if isinstance(raw_bot, dict) else None)

    @property
    def ok(self):
        return self._raw.get("status", "OK") == "OK" and self.bot is not None

    def __getattr__(self, name):
        try:
            return super().__getattr__(name)
        except AttributeError:
            if self.bot is not None:
                try:
                    return getattr(self.bot, name)
                except AttributeError:
                    pass
            raise


class UploadResult(_Object):
    @property
    def file_id(self):
        return self._raw.get("file_id")

    @property
    def upload_url(self):
        return self._raw.get("upload_url")


class FileInfo(_Object):
    def __init__(self, data=None, **kwargs):
        super().__init__(data, **kwargs)
        object.__setattr__(self, "file", _as_model(self._raw.get("file"), File))

    @property
    def download_url(self):
        value = self._raw.get("download_url")
        if value is not None:
            return value
        return getattr(self.file, "download_url", None) if self.file else None
