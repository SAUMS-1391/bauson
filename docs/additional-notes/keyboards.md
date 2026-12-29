# Keyboards

Keyboard builders convert Python objects into the platform-specific markup structures accepted by message methods.

Import from the selected platform package:

```python
from bauson.bale.keyboards import Keyboard, KeyboardRow, KeyboardButton
```

## Common Builder Classes

| Class | Responsibility |
| --- | --- |
| `KeyboardButton` | One reply-keyboard button |
| `KeyboardRow` | A row of reply-keyboard buttons |
| `Keyboard` | Reply keyboard made of rows |
| `InLineButton` | One inline-keyboard button |
| `InLineRow` | A row of inline buttons |
| `InLine` | Inline keyboard made of rows |
| `ReplyKeyboardRemove` | Markup requesting reply-keyboard removal |
| `InputFile` | Explicit file source wrapper |
| `BotCommand` | Bot command metadata |

Bale and Rubika expose additional builder classes. Rubika includes picker/selection and metadata builders; consult its platform reference for their exact constructors.

## Reply Keyboard

```python
keyboard = Keyboard(
    KeyboardRow(
        KeyboardButton("Profile"),
        KeyboardButton("Help"),
    ),
    KeyboardRow(
        KeyboardButton("Settings"),
    ),
)
```

Attach it to a message:

```python
await bot.send_message(
    "Choose an option:",
    chat_id=chat_id,
    markup=keyboard,
)
```

## Inline Keyboard

```python
keyboard = InLine(
    InLineRow(
        InLineButton("Open help", callback_data="open_help"),
    ),
)
```

Send it:

```python
await bot.send_message(
    "Select an action:",
    chat_id=chat_id,
    markup=keyboard,
)
```

## Serialization

Keyboard objects expose `to_dict()` or `to_list()` methods. The message client converts the markup to the payload expected by the platform API.

This makes the builder objects convenient for Python code while keeping serialization close to the platform implementation.

## `markup` and `reply_markup`

Some methods accept both `markup` and `reply_markup` for compatibility. If both are supplied, the selected method's implementation determines precedence. Prefer one argument consistently and check the exact method reference.

## InputFile

`InputFile` provides explicit constructors for file sources:

```python
from bauson.bale.keyboards import InputFile

local_file = InputFile.path("assets/photo.png")
remote_file = InputFile.url("https://example.org/photo.png")
existing_file = InputFile.id("PLATFORM_FILE_ID")
```

The accepted file source types and upload behavior still depend on the method and platform. `InputFile` does not make file IDs portable across messengers.

## BotCommand

`BotCommand` validates command metadata:

```python
from bauson.bale.keyboards import BotCommand

command = BotCommand("help", "Show help")
```

The command must be 1–32 characters and contain lowercase English letters, digits, or underscores. The description must be 1–256 characters.

## ReplyKeyboardRemove

Where supported, use the platform's `ReplyKeyboardRemove` builder to request removal of a reply keyboard.

```python
from bauson.bale.keyboards import ReplyKeyboardRemove
```

The exact argument expected by a send method can differ by platform.

## Platform Differences

### Bale

The Bale keyboard module exposes the common builders plus `CopyTextButton`, `LabeledPrice`, `InputSticker`, and `InputMediaPhoto` in its model module.

### Rubika

Rubika exposes advanced builders such as `ButtonSelectionItem`, `ButtonSelection`, `ButtonCalendar`, `ButtonNumberPicker`, `ButtonStringPicker`, `ButtonTextbox`, `ButtonLocation`, `MetadataPart`, and `Metadata`.

### Soroush Plus

Soroush Plus exposes the common reply/inline builders and `InputFile`. Its `Keyboard` constructor explicitly rejects unsupported keyword options rather than silently accepting them.

## Practical Rules

- Keep callback payloads short and meaningful.
- Validate callback data before taking an action.
- Do not assume advanced button types exist in every namespace.
- Use the platform-specific keyboard reference for exact button options.
