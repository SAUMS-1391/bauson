"""Bauson-compatible keyboard builders for Rubika.

The public keyboard API intentionally mirrors ``bauson.bale.keyboards``:
KeyboardButton, InLineButton, KeyboardRow, InLineRow, Keyboard and InLine.
Rubika-only button configurations are exposed as optional keyword arguments on
KeyboardButton/InLineButton and are serialized to Rubika's native keypad schema.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import ClassVar

from .enums import (
    ButtonTypeEnum,
    ButtonSelectionTypeEnum,
    ButtonSelectionSearchEnum,
    ButtonSelectionGetEnum,
    ButtonCalendarTypeEnum,
    ButtonTextboxTypeKeypadEnum,
    ButtonTextboxTypeLineEnum,
    ButtonLocationTypeEnum,
    ChatKeypadTypeEnum,
    MetadataTypeEnum,
)


def _value(value):

    if value is None:
        return None
    if hasattr(value, "to_dict"):
        return _value(value.to_dict())
    if isinstance(value, dict):
        return {key: _value(item) for key, item in value.items() if item is not None}
    if isinstance(value, (list, tuple)):
        return [_value(item) for item in value]
    return getattr(value, "value", value)


def _clean(data):
    return {key: _value(value) for key, value in data.items() if value is not None}


class ButtonSelectionItem:
    __slots__ = ("text", "image_url", "type")

    def __init__(self, text, image_url=None, type=ButtonSelectionTypeEnum.TextOnly):
        self.text = text
        self.image_url = image_url
        self.type = type

    def to_dict(self):
        return _clean({"text": self.text, "image_url": self.image_url, "type": self.type})

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class ButtonSelection:
    __slots__ = (
        "selection_id", "items", "search_type", "get_type",
        "is_multi_selection", "columns_count", "title",
    )

    def __init__(self, selection_id, items=None, search_type=None, get_type=None,
                 is_multi_selection=False, columns_count=None, title=None):
        if selection_id is None or str(selection_id) == "":
            raise ValueError("selection_id must be a non-empty value.")
        self.selection_id = str(selection_id)
        self.items = list(items or [])
        self.search_type = search_type
        self.get_type = get_type
        self.is_multi_selection = bool(is_multi_selection)
        self.columns_count = None if columns_count is None else str(columns_count)
        self.title = title

    def to_dict(self):
        return _clean({
            "selection_id": self.selection_id,
            "search_type": self.search_type,
            "get_type": self.get_type,
            "items": self.items,
            "is_multi_selection": self.is_multi_selection,
            "columns_count": self.columns_count,
            "title": self.title,
        })

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class ButtonCalendar:
    __slots__ = ("type", "default_value", "min_year", "max_year", "title")

    def __init__(self, type=ButtonCalendarTypeEnum.DateGregorian, default_value=None,
                 min_year=None, max_year=None, title=None):
        self.type = type
        self.default_value = default_value
        self.min_year = None if min_year is None else str(min_year)
        self.max_year = None if max_year is None else str(max_year)
        self.title = title

    def to_dict(self):
        return _clean({name: getattr(self, name) for name in self.__slots__})

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class ButtonNumberPicker:
    __slots__ = ("min_value", "max_value", "default_value", "title")

    def __init__(self, min_value, max_value, default_value=None, title=None):
        self.min_value = str(min_value)
        self.max_value = str(max_value)
        self.default_value = None if default_value is None else str(default_value)
        self.title = title

    def to_dict(self):
        return _clean({name: getattr(self, name) for name in self.__slots__})

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class ButtonStringPicker:
    __slots__ = ("items", "default_value", "title")

    def __init__(self, items, default_value=None, title=None):
        self.items = list(items)
        self.default_value = default_value
        self.title = title

    def to_dict(self):
        return _clean({name: getattr(self, name) for name in self.__slots__})

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class ButtonTextbox:
    __slots__ = ("type_line", "type_keypad", "place_holder", "title", "default_value")

    def __init__(self, type_line=None, type_keypad=None, place_holder=None,
                 title=None, default_value=None):
        self.type_line = type_line
        self.type_keypad = type_keypad
        self.place_holder = place_holder
        self.title = title
        self.default_value = default_value

    def to_dict(self):
        return _clean({name: getattr(self, name) for name in self.__slots__})

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class ButtonLocation:
    __slots__ = ("type", "default_pointer_location", "default_map_location", "title", "location_image_url")

    def __init__(self, type=ButtonLocationTypeEnum.Picker,
                 default_pointer_location=None, default_map_location=None, title=None,
                 location_image_url=None):
        self.type = type
        self.default_pointer_location = default_pointer_location
        self.default_map_location = default_map_location
        self.title = title
        self.location_image_url = location_image_url

    def to_dict(self):
        return _clean({name: getattr(self, name) for name in self.__slots__})

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class KeyboardButton:
    """A Rubika keypad button with the same public role as Bale's KeyboardButton.

    ``text``, ``callback_data`` and ``attribute`` follow Bale's constructor.
    Rubika additionally requires a button ``id``; when omitted it is derived
    from callback_data, or from text for simple text-only buttons.

    Rubika button-specific option builders (Selection, Calendar, etc.) are
    provided as keyword-only arguments. Unsupported Bale-only fields are
    accepted for API compatibility but fail during serialization instead of
    being silently discarded.
    """
    __slots__ = (
        "text", "callback_data", "attribute", "request_contact",
        "request_location", "url", "style", "disabled", "web_app",
        "copy_text", "id", "type", "button_selection", "button_calendar",
        "button_number_picker", "button_string_picker", "button_location",
        "button_textbox",
    )

    def __init__(self, text, callback_data=None, attribute=None, *,
                 request_contact=False, request_location=False, url=None,
                 style=None, disabled=None, web_app=None, copy_text=None,
                 id=None, type=ButtonTypeEnum.Simple, button_selection=None,
                 button_calendar=None, button_number_picker=None,
                 button_string_picker=None, button_location=None,
                 button_textbox=None):
        if not isinstance(text, str) or not text:
            raise ValueError("text must be a non-empty string.")
        if id is not None and callback_data is not None and str(id) != str(callback_data):
            raise ValueError("Use either id or callback_data, or pass the same value to both.")
        resolved_id = id if id is not None else callback_data
        if resolved_id is None:
            resolved_id = text
        if str(resolved_id) == "":
            raise ValueError("Rubika button id must be a non-empty value.")
        if request_contact and request_location:
            raise ValueError("A button cannot request both contact and location.")
        if request_contact:
            if _value(type) not in (ButtonTypeEnum.Simple.value, ButtonTypeEnum.AskMyPhoneNumber.value):
                raise ValueError("request_contact conflicts with the supplied button type.")
            type = ButtonTypeEnum.AskMyPhoneNumber
        elif request_location:
            if _value(type) not in (ButtonTypeEnum.Simple.value, ButtonTypeEnum.AskMyLocation.value):
                raise ValueError("request_location conflicts with the supplied button type.")
            type = ButtonTypeEnum.AskMyLocation

        self.text = text
        self.callback_data = callback_data
        self.attribute = attribute
        self.request_contact = bool(request_contact)
        self.request_location = bool(request_location)
        self.url = url
        self.style = style
        self.disabled = disabled
        self.web_app = web_app
        self.copy_text = copy_text
        self.id = str(resolved_id)
        self.type = type
        self.button_selection = button_selection
        self.button_calendar = button_calendar
        self.button_number_picker = button_number_picker
        self.button_string_picker = button_string_picker
        self.button_location = button_location
        self.button_textbox = button_textbox

    def to_dict(self):
        unsupported = {
            "url": self.url,
            "style": self.style,
            "disabled": self.disabled,
            "web_app": self.web_app,
            "copy_text": self.copy_text,
        }
        unsupported = [name for name, value in unsupported.items() if value is not None]
        if unsupported:
            raise NotImplementedError(
                "These Bale button options are not present in the documented Rubika keypad schema: "
                + ", ".join(unsupported)
                + ". Use a Rubika-supported ButtonTypeEnum/configuration instead."
            )

        result = _clean({
            "id": self.id,
            "type": self.type,
            "button_text": self.text,
            "button_selection": self.button_selection,
            "button_calendar": self.button_calendar,
            "button_number_picker": self.button_number_picker,
            "button_string_picker": self.button_string_picker,
            "button_location": self.button_location,
            "button_textbox": self.button_textbox,
        })
        if self.attribute is not None:
            if isinstance(self.attribute, dict):
                result.update(self.attribute)
            else:
                result["attribute"] = self.attribute
        return result


class InLineButton(KeyboardButton):
    """Inline variant of :class:`KeyboardButton`, matching Bale's API."""

    Red: ClassVar[str] = "danger"
    Green: ClassVar[str] = "success"
    Blue: ClassVar[str] = "primary"

    def __init__(self, text, url=None, callback_data=None, copy_text=None,
                 web_app=None, style=None, disabled=None, *, id=None,
                 type=ButtonTypeEnum.Simple, button_selection=None,
                 button_calendar=None, button_number_picker=None,
                 button_string_picker=None, button_location=None,
                 button_textbox=None, attribute=None, request_contact=False,
                 request_location=False):
        super().__init__(
            text, callback_data=callback_data, attribute=attribute,
            request_contact=request_contact, request_location=request_location,
            url=url, copy_text=copy_text, web_app=web_app, style=style,
            disabled=disabled, id=id, type=type,
            button_selection=button_selection, button_calendar=button_calendar,
            button_number_picker=button_number_picker,
            button_string_picker=button_string_picker,
            button_location=button_location, button_textbox=button_textbox,
        )

    def to_dict(self):
        return super().to_dict()


class InLineRow:
    __slots__ = ("buttons",)

    def __init__(self, *buttons):
        if len(buttons) == 1 and isinstance(buttons[0], (list, tuple)):
            buttons = tuple(buttons[0])
        converted = []
        for button in buttons:
            if isinstance(button, InLineButton):
                converted.append(button)
            elif isinstance(button, KeyboardButton):
                converted.append(InLineButton(
                    button.text, url=button.url, callback_data=button.callback_data,
                    copy_text=button.copy_text, web_app=button.web_app,
                    style=button.style, disabled=button.disabled,
                    id=button.id, attribute=button.attribute,
                    type=button.type,
                    request_contact=button.request_contact,
                    request_location=button.request_location,
                    button_selection=button.button_selection,
                    button_calendar=button.button_calendar,
                    button_number_picker=button.button_number_picker,
                    button_string_picker=button.button_string_picker,
                    button_location=button.button_location,
                    button_textbox=button.button_textbox,
                ))
            elif isinstance(button, str):
                converted.append(InLineButton(button))
            else:
                converted.append(button)
        self.buttons = converted

    def to_list(self):
        result = []
        for button in self.buttons:
            if not hasattr(button, "to_dict"):
                raise TypeError("InLineRow items must provide to_dict().")
            result.append(button.to_dict())
        return result


class KeyboardRow:
    __slots__ = ("buttons",)

    def __init__(self, *buttons):
        if len(buttons) == 1 and isinstance(buttons[0], (list, tuple)):
            buttons = tuple(buttons[0])
        self.buttons = [
            button if isinstance(button, KeyboardButton)
            else KeyboardButton(button) if isinstance(button, str)
            else button
            for button in buttons
        ]

    def to_list(self):
        result = []
        for button in self.buttons:
            if not hasattr(button, "to_dict"):
                raise TypeError("KeyboardRow items must provide to_dict().")
            result.append(button.to_dict())
        return result


class InLine:
    __slots__ = ("rows",)

    def __init__(self, *rows):
        if len(rows) == 1 and isinstance(rows[0], (list, tuple)):
            rows = tuple(rows[0])
        self.rows = [row if isinstance(row, InLineRow) else InLineRow(*row) for row in rows]

    def to_dict(self):
        return {"rows": [{"buttons": row.to_list()} for row in self.rows]}

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class Keyboard:
    __slots__ = ("rows", "one_time_keyboard", "resize_keyboard", "selective")

    def __init__(self, *rows, one_time=False, resize=True, selective=False):
        if len(rows) == 1 and isinstance(rows[0], (list, tuple)):
            rows = tuple(rows[0])
        if selective:
            raise NotImplementedError("Rubika's documented chat keypad schema has no selective option.")
        self.rows = [row if isinstance(row, KeyboardRow) else KeyboardRow(*row) for row in rows]
        self.one_time_keyboard = one_time
        self.resize_keyboard = resize
        self.selective = False

    def to_dict(self):
        return {
            "rows": [{"buttons": row.to_list()} for row in self.rows],
            "one_time_keyboard": self.one_time_keyboard,
            "resize_keyboard": self.resize_keyboard,
        }

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class InputFile:
    __slots__ = ("kind", "value")

    def __init__(self, kind, value):
        if kind not in {"path", "url", "id"}:
            raise ValueError("InputFile kind must be 'path', 'url' or 'id'.")
        self.kind = kind
        self.value = str(value)

    @classmethod
    def path(cls, value):
        return cls("path", Path(value))

    @classmethod
    def url(cls, value):
        return cls("url", value)

    @classmethod
    def id(cls, value):
        return cls("id", value)

    def __str__(self):
        return str(self.value)


class BotCommand:
    __slots__ = ("command", "description")

    def __init__(self, command, description):
        self.command = command
        self.description = description

    def to_dict(self):
        return {"command": self.command, "description": self.description}


class ReplyKeyboardRemove:
    __slots__ = ("remove_keyboard", "selective")

    def __init__(self, selective=False):
        if selective:
            raise NotImplementedError("Rubika's documented chat keypad API does not support selective removal.")
        self.remove_keyboard = True
        self.selective = False

    def to_dict(self):
        return {"chat_keypad_type": ChatKeypadTypeEnum.Remove.value}


class MetadataPart:
    """Rubika-only message metadata, shaped like the other Bauson builders."""
    __slots__ = ("type", "from_index", "length", "link_url", "mention_text_user_id")

    def __init__(self, type, from_index, length, *, link_url=None,
                 mention_text_user_id=None):
        if isinstance(from_index, bool) or not isinstance(from_index, int) or from_index < 0:
            raise ValueError("from_index must be a non-negative integer.")
        if isinstance(length, bool) or not isinstance(length, int) or length <= 0:
            raise ValueError("length must be a positive integer.")
        self.type = type
        self.from_index = from_index
        self.length = length
        self.link_url = link_url
        self.mention_text_user_id = mention_text_user_id

    def to_dict(self):
        return _clean({name: getattr(self, name) for name in self.__slots__})

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)


class Metadata:
    """Rubika-only metadata collection (up to 30 UTF-16-indexed parts)."""
    __slots__ = ("meta_data_parts",)

    def __init__(self, *parts):
        if len(parts) == 1 and isinstance(parts[0], (list, tuple)):
            parts = tuple(parts[0])
        if len(parts) > 30:
            raise ValueError("Rubika supports at most 30 metadata parts per message.")
        if not all(isinstance(part, MetadataPart) for part in parts):
            raise TypeError("Metadata accepts only MetadataPart objects.")
        self.meta_data_parts = list(parts)

    def validate(self, text):
        if not isinstance(text, str):
            raise TypeError("text must be a string when validating metadata.")
        text_length = len(text.encode("utf-16-le")) // 2
        for part in self.meta_data_parts:
            if part.from_index + part.length > text_length:
                raise ValueError("Metadata range exceeds the UTF-16 length of the message text.")
            kind = _value(part.type)
            if kind == MetadataTypeEnum.Link.value and not part.link_url:
                raise ValueError("link_url is required for Link metadata.")
            if kind == MetadataTypeEnum.MentionText.value and not part.mention_text_user_id:
                raise ValueError("mention_text_user_id is required for MentionText metadata.")

    def to_dict(self):
        return {"meta_data_parts": [part.to_dict() for part in self.meta_data_parts]}

    def __str__(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)




