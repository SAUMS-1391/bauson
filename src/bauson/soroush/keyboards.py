"""Keyboard helpers matching Bauson's public API and Soroush Plus Bot API."""
from pathlib import Path


class KeyboardButton:
    __slots__ = ("text", "attribute", "request_contact", "request_location")

    def __init__(self, text, callback_data=None, attribute=None, *,
                 request_contact=False, request_location=False, **unsupported):
        if unsupported:
            names = ", ".join(sorted(unsupported))
            raise TypeError(f"Unsupported Soroush keyboard button option(s): {names}")
        if callback_data is not None:
            raise TypeError("callback_data is only supported by InLineButton.")
        if not isinstance(text, str) or not text:
            raise ValueError("Keyboard button text must be a non-empty string.")
        self.text = text
        self.attribute = attribute
        self.request_contact = bool(request_contact)
        self.request_location = bool(request_location)
        if self.request_contact and self.request_location:
            raise ValueError("A keyboard button cannot request both contact and location.")

    def to_dict(self):
        result = {"text": self.text}
        if self.request_contact:
            result["request_contact"] = True
        if self.request_location:
            result["request_location"] = True
        if self.attribute is not None:
            if not isinstance(self.attribute, dict):
                raise TypeError("Soroush keyboard button attribute must be a dictionary.")
            unsupported = set(self.attribute) - {"request_contact", "request_location"}
            if unsupported:
                raise ValueError("Unsupported Soroush keyboard button attribute(s): " + ", ".join(sorted(unsupported)))
            result.update(self.attribute)
        if result.get("request_contact") and result.get("request_location"):
            raise ValueError("A keyboard button cannot request both contact and location.")
        return result


class InLineButton:
    __slots__ = ("text", "url", "callback_data")

    def __init__(self, text, url=None, callback_data=None, **unsupported):
        if unsupported:
            names = ", ".join(sorted(unsupported))
            raise TypeError(f"Unsupported Soroush inline button option(s): {names}")
        if not isinstance(text, str) or not text:
            raise ValueError("Inline button text must be a non-empty string.")
        if (url is None) == (callback_data is None):
            raise ValueError("Exactly one of url or callback_data must be provided for an inline button.")
        if callback_data is not None and not isinstance(callback_data, str):
            raise TypeError("callback_data must be a string.")
        if callback_data is not None and not 1 <= len(callback_data.encode("utf-8")) <= 64:
            raise ValueError("callback_data must contain between 1 and 64 UTF-8 bytes.")
        self.text = text
        self.url = url
        self.callback_data = callback_data

    def to_dict(self):
        result = {"text": self.text}
        if self.url is not None:
            result["url"] = self.url
        if self.callback_data is not None:
            result["callback_data"] = self.callback_data
        return result


class InLineRow:
    __slots__ = ("buttons",)

    def __init__(self, *buttons):
        if len(buttons) == 1 and isinstance(buttons[0], (list, tuple)):
            buttons = tuple(buttons[0])
        self.buttons = [b if isinstance(b, InLineButton) else InLineButton(b)
                        if isinstance(b, str) else b for b in buttons]

    def to_list(self):
        if any(not hasattr(button, "to_dict") for button in self.buttons):
            raise TypeError("InLineRow items must provide to_dict().")
        return [button.to_dict() for button in self.buttons]


class KeyboardRow:
    __slots__ = ("buttons",)

    def __init__(self, *buttons):
        if len(buttons) == 1 and isinstance(buttons[0], (list, tuple)):
            buttons = tuple(buttons[0])
        self.buttons = [b if isinstance(b, KeyboardButton) else KeyboardButton(b)
                        if isinstance(b, str) else b for b in buttons]

    def to_list(self):
        if any(not hasattr(button, "to_dict") for button in self.buttons):
            raise TypeError("KeyboardRow items must provide to_dict().")
        return [button.to_dict() for button in self.buttons]


class InLine:
    __slots__ = ("rows",)

    def __init__(self, *rows):
        if len(rows) == 1 and isinstance(rows[0], (list, tuple)):
            rows = tuple(rows[0])
        self.rows = [row if isinstance(row, InLineRow) else InLineRow(*row)
                     for row in rows]

    def to_dict(self):
        return {"inline_keyboard": [row.to_list() for row in self.rows]}

    def __str__(self):
        import json
        return json.dumps(self.to_dict(), ensure_ascii=False)


class Keyboard:
    __slots__ = ("rows", "one_time_keyboard", "resize_keyboard", "input_field_placeholder")

    def __init__(self, *rows, one_time=False, resize=True,
                 input_field_placeholder=None, **unsupported):
        if unsupported:
            names = ", ".join(sorted(unsupported))
            raise TypeError(f"Unsupported Soroush reply keyboard option(s): {names}")
        if len(rows) == 1 and isinstance(rows[0], (list, tuple)):
            rows = tuple(rows[0])
        self.rows = [row if isinstance(row, KeyboardRow) else KeyboardRow(*row)
                     for row in rows]
        if input_field_placeholder is not None and (
            not isinstance(input_field_placeholder, str)
            or not 1 <= len(input_field_placeholder) <= 64
        ):
            raise ValueError("input_field_placeholder must contain between 1 and 64 characters.")
        self.one_time_keyboard = bool(one_time)
        self.resize_keyboard = bool(resize)
        self.input_field_placeholder = input_field_placeholder

    def to_dict(self):
        result = {
            "keyboard": [row.to_list() for row in self.rows],
            "one_time_keyboard": self.one_time_keyboard,
            "resize_keyboard": self.resize_keyboard,
        }
        if self.input_field_placeholder is not None:
            result["input_field_placeholder"] = self.input_field_placeholder
        return result

    def __str__(self):
        import json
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


class ReplyKeyboardRemove:
    __slots__ = ("remove_keyboard",)

    def __init__(self):
        self.remove_keyboard = True

    def to_dict(self):
        return {"remove_keyboard": True}



class BotCommand:
    __slots__ = ("command", "description")

    def __init__(self, command, description):
        import re
        if not isinstance(command, str) or not 1 <= len(command) <= 32:
            raise ValueError("Bot command must contain between 1 and 32 characters.")
        if re.fullmatch(r"[a-z0-9_]+", command) is None:
            raise ValueError("Bot command may contain only lowercase English letters, digits and underscores.")
        if not isinstance(description, str) or not 1 <= len(description) <= 256:
            raise ValueError("Bot command description must contain between 1 and 256 characters.")
        self.command = command
        self.description = description

    def to_dict(self):
        return {"command": self.command, "description": self.description}
