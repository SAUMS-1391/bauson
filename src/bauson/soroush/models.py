"""Soroush Plus Bot API objects, with Bauson-compatible convenience aliases."""
from __future__ import annotations

import json
from typing import Any


def _plain(value):
    if hasattr(value, "to_dict"):
        return value.to_dict()
    if isinstance(value, (list, tuple)):
        return [_plain(item) for item in value]
    if isinstance(value, dict):
        return {key: _plain(item) for key, item in value.items()}
    return value


class _Object:
    """Lightweight object wrapper retaining the original API payload."""
    __slots__ = ("_raw",)

    def __init__(self, data=None, **kwargs):
        raw = dict(data or {}) if isinstance(data, dict) else {}
        raw.update(kwargs)
        object.__setattr__(self, "_raw", raw)

    def __getattr__(self, name):
        raw = object.__getattribute__(self, "_raw")
        aliases = {
            "id": "file_id", "unique_id": "file_unique_id",
            "size": "file_size", "name": "file_name",
        }
        key = aliases.get(name, name)
        if key in raw:
            return raw[key]
        raise AttributeError(name)

    def __getitem__(self, key):
        return self._raw[key]

    def get(self, key, default=None):
        return self._raw.get(key, default)

    def to_dict(self):
        return _plain(self._raw)

    def __str__(self):
        return json.dumps(self._raw, ensure_ascii=False, indent=4)

    __repr__ = __str__


class User(_Object):
    __slots__ = (
        "id", "is_bot", "first_name", "last_name", "full_name", "username",
        "language_code", "can_join_groups", "can_read_all_group_messages",
        "supports_inline_queries",
    )

    def __init__(self, data=None):
        super().__init__(data)
        raw = self._raw
        self.id = raw.get("id")
        self.is_bot = raw.get("is_bot")
        self.first_name = raw.get("first_name")
        self.last_name = raw.get("last_name")
        self.full_name = f"{self.first_name or ''} {self.last_name or ''}".strip()
        self.username = raw.get("username")
        self.language_code = raw.get("language_code")
        self.can_join_groups = raw.get("can_join_groups")
        self.can_read_all_group_messages = raw.get("can_read_all_group_messages")
        self.supports_inline_queries = raw.get("supports_inline_queries")


class ChatPhoto(_Object):
    pass


class ChatPermissions(_Object):
    pass


class ChatLocation(_Object):
    pass


class Chat(_Object):
    __slots__ = ("id", "type", "title", "username", "first_name", "last_name",
                 "full_name", "photo", "pinned_message", "permissions", "location", "_raw")

    def __init__(self, data=None):
        super().__init__(data)
        raw = self._raw
        self.id = raw.get("id")
        self.type = raw.get("type")
        self.title = raw.get("title")
        self.username = raw.get("username")
        self.first_name = raw.get("first_name")
        self.last_name = raw.get("last_name")
        self.full_name = f"{self.first_name or ''} {self.last_name or ''}".strip()
        self.photo = ChatPhoto(raw["photo"]) if isinstance(raw.get("photo"), dict) else None
        self.pinned_message = Message(raw["pinned_message"]) if isinstance(raw.get("pinned_message"), dict) else None
        self.permissions = ChatPermissions(raw["permissions"]) if isinstance(raw.get("permissions"), dict) else None
        self.location = ChatLocation(raw["location"]) if isinstance(raw.get("location"), dict) else None


class PhotoSize(_Object):
    __slots__ = ("id", "unique_id", "file_id", "file_unique_id", "width", "height", "size", "file_size", "_raw")

    def __init__(self, data=None):
        super().__init__(data)
        raw = self._raw
        self.id = self.file_id = raw.get("file_id")
        self.unique_id = self.file_unique_id = raw.get("file_unique_id")
        self.width = raw.get("width")
        self.height = raw.get("height")
        self.size = self.file_size = raw.get("file_size")


class Photo:
    __slots__ = ("photos", "_raw")

    def __init__(self, data=None):
        self._raw = data or []
        self.photos = [PhotoSize(item) for item in self._raw if isinstance(item, dict)]

    def __getitem__(self, index):
        return self.photos[index]

    def __len__(self):
        return len(self.photos)

    def __iter__(self):
        return iter(self.photos)

    def __bool__(self):
        return bool(self.photos)

    def to_dict(self):
        return [item.to_dict() for item in self.photos]

    def __str__(self):
        return json.dumps(self._raw, ensure_ascii=False, indent=4)

    __repr__ = __str__


class Animation(_Object):
    pass


class Audio(_Object):
    pass


class Document(_Object):
    pass


class Video(_Object):
    pass


class VideoNote(_Object):
    pass


class Voice(_Object):
    pass


class Contact(_Object):
    pass


class Location(_Object):
    pass


class MessageEntity(_Object):
    __slots__ = ("user", "_raw")

    def __init__(self, data=None):
        super().__init__(data)
        self.user = User(self._raw["user"]) if isinstance(self._raw.get("user"), dict) else None


class _ObjectList:
    __slots__ = ("items",)
    object_type = _Object

    def __init__(self, data=None):
        self.items = [self.object_type(item) for item in (data or []) if isinstance(item, dict)]

    def __getitem__(self, index):
        return self.items[index]

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return iter(self.items)

    def __bool__(self):
        return bool(self.items)

    def to_dict(self):
        return [item.to_dict() for item in self.items]


class Entities(_ObjectList):
    object_type = MessageEntity


class Message(_Object):
    __slots__ = (
        "message_id", "date", "chat", "author", "from_user", "text", "entities",
        "animation", "audio", "document", "photo", "sticker", "video", "video_note",
        "voice", "caption", "caption_entities", "contact", "location",
        "reply_to_message", "forward_date", "forward_from", "forward_from_chat",
        "forward_from_message_id", "forward_sender_name", "forward_signature",
        "via_bot", "media_group_id", "edit_date", "has_protected_content",
        "new_chat_title", "new_chat_photo", "pinned_message", "reply_markup",
        "_bot", "_raw",
    )

    def __init__(self, data=None, bot=None):
        super().__init__(data)
        raw = self._raw
        self.message_id = raw.get("message_id")
        self.date = raw.get("date")
        self.chat = Chat(raw.get("chat") or {})
        self.author = User(raw.get("from") or {})
        self.from_user = self.author
        self.text = raw.get("text")
        self.entities = Entities(raw.get("entities")) if raw.get("entities") is not None else None
        self.animation = Animation(raw["animation"]) if isinstance(raw.get("animation"), dict) else None
        self.audio = Audio(raw["audio"]) if isinstance(raw.get("audio"), dict) else None
        self.document = Document(raw["document"]) if isinstance(raw.get("document"), dict) else None
        self.photo = Photo(raw["photo"]) if isinstance(raw.get("photo"), list) else None
        self.sticker = Sticker(raw["sticker"]) if isinstance(raw.get("sticker"), dict) else None
        self.video = Video(raw["video"]) if isinstance(raw.get("video"), dict) else None
        self.video_note = VideoNote(raw["video_note"]) if isinstance(raw.get("video_note"), dict) else None
        self.voice = Voice(raw["voice"]) if isinstance(raw.get("voice"), dict) else None
        self.caption = raw.get("caption")
        self.caption_entities = Entities(raw.get("caption_entities")) if raw.get("caption_entities") is not None else None
        self.contact = Contact(raw["contact"]) if isinstance(raw.get("contact"), dict) else None
        self.location = Location(raw["location"]) if isinstance(raw.get("location"), dict) else None
        self.reply_to_message = Message(raw["reply_to_message"], bot=bot) if isinstance(raw.get("reply_to_message"), dict) else None
        self.forward_date = raw.get("forward_date")
        self.forward_from = User(raw["forward_from"]) if isinstance(raw.get("forward_from"), dict) else None
        self.forward_from_chat = Chat(raw["forward_from_chat"]) if isinstance(raw.get("forward_from_chat"), dict) else None
        self.forward_from_message_id = raw.get("forward_from_message_id")
        self.forward_sender_name = raw.get("forward_sender_name")
        self.forward_signature = raw.get("forward_signature")
        self.via_bot = User(raw["via_bot"]) if isinstance(raw.get("via_bot"), dict) else None
        self.media_group_id = raw.get("media_group_id")
        self.edit_date = raw.get("edit_date")
        self.has_protected_content = raw.get("has_protected_content")
        self.new_chat_title = raw.get("new_chat_title")
        self.new_chat_photo = Photo(raw["new_chat_photo"]) if isinstance(raw.get("new_chat_photo"), list) else None
        self.pinned_message = Message(raw["pinned_message"], bot=bot) if isinstance(raw.get("pinned_message"), dict) else None
        self.reply_markup = raw.get("reply_markup")
        self._bot = bot


class CallbackQuery(_Object):
    __slots__ = (
        "id", "author", "from_user", "message", "inline_message_id",
        "data", "game_short_name", "_raw",
    )

    def __init__(self, data=None, bot=None):
        super().__init__(data)
        raw = self._raw
        self.id = raw.get("id")
        self.author = User(raw.get("from") or {})
        self.from_user = self.author
        self.message = Message(raw["message"], bot=bot) if isinstance(raw.get("message"), dict) else None
        self.inline_message_id = raw.get("inline_message_id")
        self.data = raw.get("data")
        self.game_short_name = raw.get("game_short_name")


class Update(_Object):
    """Incoming Soroush Plus update, exposing the same top-level conveniences as Bale."""
    __slots__ = (
        "update_id", "message", "edited_message", "callback_query", "author", "chat",
        "message_id", "date", "text", "caption", "entities", "caption_entities",
        "animation", "audio", "document", "photo", "sticker", "video", "video_note",
        "voice", "contact", "location", "reply_to_message", "forward_date",
        "forward_from", "forward_from_chat", "forward_from_message_id",
        "forward_sender_name", "forward_signature", "via_bot", "media_group_id", "edit_date",
        "has_protected_content", "new_chat_title", "new_chat_photo", "pinned_message",
        "reply_markup", "_bot", "_raw",
    )

    def __init__(self, data=None, instance=None):
        super().__init__(data)
        raw = self._raw
        self._bot = instance
        self.update_id = raw.get("update_id")
        self.message = Message(raw["message"], bot=instance) if isinstance(raw.get("message"), dict) else None
        self.edited_message = Message(raw["edited_message"], bot=instance) if isinstance(raw.get("edited_message"), dict) else None
        callback = raw.get("callback_query")
        self.callback_query = CallbackQuery(callback, bot=instance) if isinstance(callback, dict) else None
        source = self.message or self.edited_message
        if source is None and self.callback_query is not None:
            source = self.callback_query.message
        source_data = source._raw if source is not None else {}
        self.author = source.author if source is not None else (self.callback_query.author if self.callback_query else User({}))
        self.chat = source.chat if source is not None else Chat({})
        self.message_id = source_data.get("message_id")
        self.date = source_data.get("date")
        self.text = source_data.get("text")
        self.caption = source_data.get("caption")
        self.entities = source.entities if source is not None else None
        self.caption_entities = source.caption_entities if source is not None else None
        for name in ("animation", "audio", "document", "photo", "sticker", "video", "video_note", "voice", "contact", "location", "reply_to_message"):
            setattr(self, name, getattr(source, name, None) if source is not None else None)
        for name in ("forward_date", "forward_from", "forward_from_chat", "forward_from_message_id", "forward_sender_name", "forward_signature", "via_bot", "media_group_id", "edit_date", "has_protected_content", "new_chat_title", "new_chat_photo", "pinned_message", "reply_markup"):
            setattr(self, name, getattr(source, name, None) if source is not None else None)

    @property
    def user_id(self):
        if self.callback_query is not None:
            return self.callback_query.author.id
        return self.author.id

    @property
    def chat_id(self):
        if self.chat is not None:
            return self.chat.id
        if self.callback_query and self.callback_query.message:
            return self.callback_query.message.chat.id
        return None

    @property
    def chat_type(self):
        if self.chat is not None:
            return self.chat.type
        if self.callback_query and self.callback_query.message:
            return self.callback_query.message.chat.type
        return None


class UserProfilePhotos(_Object):
    __slots__ = ("total_count", "photos", "_raw")

    def __init__(self, data=None):
        envelope = data or {}
        raw = envelope.get("result") if isinstance(envelope, dict) and isinstance(envelope.get("result"), dict) else envelope
        super().__init__(raw if isinstance(raw, dict) else {})
        self.total_count = self._raw.get("total_count")
        self.photos = [[PhotoSize(size) for size in group if isinstance(size, dict)]
                       for group in self._raw.get("photos", [])]


class File(_Object):
    __slots__ = ("file_id", "file_unique_id", "file_size", "file_path", "id", "unique_id", "size", "path", "_raw")

    def __init__(self, data=None):

        raw = data or {}
        if isinstance(raw, dict) and isinstance(raw.get("result"), dict):
            envelope = raw
            raw = envelope["result"]
        else:
            envelope = {"ok": True, "result": raw}
        super().__init__(raw)
        self.file_id = self.id = raw.get("file_id")
        self.file_unique_id = self.unique_id = raw.get("file_unique_id")
        self.file_size = self.size = raw.get("file_size")
        self.file_path = self.path = raw.get("file_path")
        self._raw = {**envelope, "result": raw}


class WebhookInfo(_Object):
    __slots__ = ("ok", "url", "has_custom_certificate", "pending_update_count", "ip_address", "last_error_date", "last_error_message", "max_connections", "allowed_updates", "error_code", "error_description", "_raw")

    def __init__(self, data=None):
        envelope = data or {}
        raw = envelope.get("result") or {}
        super().__init__(envelope)
        self.ok = envelope.get("ok")
        self.error_code = envelope.get("error_code")
        self.error_description = envelope.get("description")
        for name in ("url", "has_custom_certificate", "pending_update_count", "ip_address", "last_error_date", "last_error_message", "max_connections", "allowed_updates"):
            setattr(self, name, raw.get(name))


class GetMeResponse(_Object):
    __slots__ = (
        "ok", "result", "username", "first_name", "id", "can_join_groups",
        "can_read_all_group_messages", "supports_inline_queries", "error_code",
        "error_description", "_raw",
    )

    def __init__(self, data=None):
        envelope = data or {}
        raw = envelope.get("result") or {}
        super().__init__(envelope)
        self.ok = envelope.get("ok")
        self.result = User(raw)
        self.username = raw.get("username")
        self.first_name = raw.get("first_name")
        self.id = raw.get("id")
        self.can_join_groups = raw.get("can_join_groups")
        self.can_read_all_group_messages = raw.get("can_read_all_group_messages")
        self.supports_inline_queries = raw.get("supports_inline_queries")
        self.error_code = envelope.get("error_code")
        self.error_description = envelope.get("description")


class MessageResponse(_Object):
    __slots__ = ("ok", "result", "message_id", "author", "from_user", "date", "chat", "text", "caption", "photo", "document", "audio", "voice", "video", "video_note", "animation", "sticker", "location", "contact", "entities", "caption_entities", "media_group_id", "error_code", "error_description", "_raw")

    def __init__(self, data=None):
        envelope = data or {}
        raw = envelope.get("result") or {}
        super().__init__(envelope)
        self.ok = envelope.get("ok")
        self.error_code = envelope.get("error_code")
        self.error_description = envelope.get("description")
        self.result = Message(raw) if isinstance(raw, dict) else raw
        self.message_id = raw.get("message_id") if isinstance(raw, dict) else None
        self.author = User(raw.get("from") or {}) if isinstance(raw, dict) else User({})
        self.from_user = self.author
        self.date = raw.get("date") if isinstance(raw, dict) else None
        self.chat = Chat(raw.get("chat") or {}) if isinstance(raw, dict) else Chat({})
        self.text = raw.get("text") if isinstance(raw, dict) else None
        self.caption = raw.get("caption") if isinstance(raw, dict) else None
        self.photo = Photo(raw.get("photo")) if isinstance(raw, dict) and isinstance(raw.get("photo"), list) else None
        for name, kind in (("document", Document), ("audio", Audio), ("voice", Voice), ("video", Video), ("video_note", VideoNote), ("animation", Animation), ("sticker", Sticker), ("location", Location), ("contact", Contact)):
            value = raw.get(name) if isinstance(raw, dict) else None
            setattr(self, name, kind(value) if isinstance(value, dict) else None)
        self.entities = Entities(raw.get("entities")) if isinstance(raw, dict) and raw.get("entities") is not None else None
        self.caption_entities = Entities(raw.get("caption_entities")) if isinstance(raw, dict) and raw.get("caption_entities") is not None else None
        self.media_group_id = raw.get("media_group_id") if isinstance(raw, dict) else None


class SendMediaResult(MessageResponse):
    __slots__ = ()


class SendMediaGroupResult(_Object):
    __slots__ = ("ok", "messages", "error_code", "error_description", "_raw")

    def __init__(self, data=None):
        envelope = data or {}
        super().__init__(envelope)
        self.ok = envelope.get("ok")
        self.error_code = envelope.get("error_code")
        self.error_description = envelope.get("description")
        self.messages = [MessageResponse({"ok": self.ok, "result": item}) for item in (envelope.get("result") or [])]

    def __getitem__(self, index):
        return self.messages[index]

    def __len__(self):
        return len(self.messages)

    def __iter__(self):
        return iter(self.messages)


class ApiResponse(_Object):
    __slots__ = ("ok", "error_code", "error_description", "result", "_raw")

    def __init__(self, data=None):
        data = data or {}
        super().__init__(data)
        self.ok = data.get("ok")
        self.error_code = data.get("error_code")
        self.error_description = data.get("description")
        self.result = data.get("result")


class MessageId(_Object):
    __slots__ = ("ok", "result", "message_id", "error_code", "error_description", "_raw")

    def __init__(self, data=None):
        envelope = data or {}
        super().__init__(envelope)
        raw = envelope.get("result") if isinstance(envelope, dict) else None
        self.ok = envelope.get("ok") if isinstance(envelope, dict) else None
        self.result = _Object(raw) if isinstance(raw, dict) else raw
        self.message_id = raw.get("message_id") if isinstance(raw, dict) else None
        self.error_code = envelope.get("error_code") if isinstance(envelope, dict) else None
        self.error_description = envelope.get("description") if isinstance(envelope, dict) else None


class BotCommand(_Object):
    __slots__ = ("command", "description", "_raw")

    def __init__(self, data=None, description=None):
        import re
        if isinstance(data, str):
            raw = {"command": data, "description": description}
        else:
            raw = dict(data or {})
        command = raw.get("command")
        description = raw.get("description")
        if not isinstance(command, str) or not 1 <= len(command) <= 32 or re.fullmatch(r"[a-z0-9_]+", command) is None:
            raise ValueError("Bot commands must be 1-32 characters and use lowercase English letters, digits or underscores.")
        if not isinstance(description, str) or not 1 <= len(description) <= 256:
            raise ValueError("Bot command descriptions must contain 1-256 characters.")
        super().__init__(raw)
        self.command = command
        self.description = description


class BotCommandScopeDefault(_Object):
    def __init__(self):
        super().__init__({"type": "default"})


class BotCommandScopeAllPrivateChats(_Object):
    def __init__(self):
        super().__init__({"type": "all_private_chats"})


class BotCommandScopeChat(_Object):
    def __init__(self, chat_id):
        super().__init__({"type": "chat", "chat_id": chat_id})


class ResponseParameters(_Object):
    pass


class Sticker(_Object):
    __slots__ = ("thumb", "mask_position", "_raw")

    def __init__(self, data=None):
        super().__init__(data)
        self.thumb = PhotoSize(self._raw["thumb"]) if isinstance(self._raw.get("thumb"), dict) else None
        self.mask_position = MaskPosition(self._raw["mask_position"]) if isinstance(self._raw.get("mask_position"), dict) else None


class StickerSet(_Object):
    __slots__ = ("stickers", "thumb", "_raw")

    def __init__(self, data=None):
        super().__init__(data)
        self.stickers = [Sticker(item) for item in self._raw.get("stickers", []) if isinstance(item, dict)]
        self.thumb = PhotoSize(self._raw["thumb"]) if isinstance(self._raw.get("thumb"), dict) else None


class MaskPosition(_Object):
    pass


class InputMedia(_Object):
    def __init__(self, media, *, type, caption=None, parse_mode=None, caption_entities=None, **kwargs):
        data = {"type": type, "media": media}
        if caption is not None:
            data["caption"] = caption
        if parse_mode is not None:
            data["parse_mode"] = parse_mode
        if caption_entities is not None:
            data["caption_entities"] = caption_entities
        data.update(kwargs)
        super().__init__(data)


class InputMediaAnimation(InputMedia):
    def __init__(self, media, **kwargs):
        super().__init__(media, type="animation", **kwargs)


class InputMediaPhoto(InputMedia):
    def __init__(self, media, **kwargs):
        super().__init__(media, type="photo", **kwargs)


class InputMediaLivePhoto(InputMedia):
    def __init__(self, media, **kwargs):
        super().__init__(media, type="live_photo", **kwargs)


class InputMediaVideo(InputMedia):
    def __init__(self, media, **kwargs):
        super().__init__(media, type="video", **kwargs)


class InputMediaAudio(InputMedia):
    def __init__(self, media, **kwargs):
        super().__init__(media, type="audio", **kwargs)


class InputMediaDocument(InputMedia):
    def __init__(self, media, **kwargs):
        super().__init__(media, type="document", **kwargs)



Entity = MessageEntity
Media = Video
Thumb = PhotoSize
