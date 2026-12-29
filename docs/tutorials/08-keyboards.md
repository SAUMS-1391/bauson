# 08. Keyboards

Keyboards let users interact with a bot through structured buttons instead of typing every response.

Bauson provides keyboard builders in each platform package. Their shared structure is similar, while button options and serialization can differ.

## Import Keyboard Classes

For Bale:

```python
from bauson.bale.keyboards import (
    Keyboard,
    KeyboardButton,
    KeyboardRow,
    InLine,
    InLineButton,
    InLineRow,
)
```

Use the corresponding `bauson.rubika.keyboards` or `bauson.soroush.keyboards` namespace for another platform.

## Reply Keyboard

A reply keyboard displays choices in the chat input area.

### Create buttons and rows

```python
reply_keyboard = Keyboard(
    KeyboardRow(
        KeyboardButton("Profile"),
        KeyboardButton("Help"),
    ),
    KeyboardRow(
        KeyboardButton("Settings"),
    ),
)
```

### Send the keyboard

```python
await bot.send_message(
    "Choose an option:",
    chat_id=chat_id,
    markup=reply_keyboard,
)
```

The `Keyboard` constructor accepts rows. Each `KeyboardRow` accepts one or more buttons.

## Inline Keyboard

An inline keyboard attaches buttons to a bot message.

### Create an inline button

```python
inline_keyboard = InLine(
    InLineRow(
        InLineButton("Open help", callback_data="open_help"),
    ),
)
```

### Send it with a message

```python
await bot.send_message(
    "What would you like to do?",
    chat_id=chat_id,
    markup=inline_keyboard,
)
```

`InLineButton` can represent callback buttons and, on supported platforms, URL buttons and other options. Check the selected platform's keyboard reference for exact constructor arguments.

## Handle a Callback

Register a handler with `filters.callback_query()`.

```python
@bot.on_update(filters.callback_query("open_help"))
async def open_help(update):
    await bot.send_message(
        "Here is the help information.",
        chat_id=update.chat_id,
    )
```

The string passed to `callback_query()` is matched against the callback data exposed by the platform update model.

## Keyboard Classes at a Glance

| Class | Role |
| --- | --- |
| `KeyboardButton` | A reply-keyboard button |
| `KeyboardRow` | A row of reply-keyboard buttons |
| `Keyboard` | A reply keyboard composed of rows |
| `InLineButton` | An inline-keyboard button |
| `InLineRow` | A row of inline-keyboard buttons |
| `InLine` | An inline keyboard composed of rows |
| `ReplyKeyboardRemove` | A builder for removing a reply keyboard where supported |

## Platform Differences

### Rubika

Rubika keyboard buttons have additional native configuration. The current constructor can derive a button ID from `callback_data` or text when an ID is not supplied. Rubika also exposes additional button builders, such as selection, calendar, number picker, string picker, textbox, and location options.

### Soroush Plus

The Soroush Plus keyboard implementation intentionally accepts a narrower option set. Do not pass platform-specific button options unless the Soroush keyboard reference lists them.

### Bale

Bale has its own keyboard options, including button attributes and optional request fields. Check its keyboard reference when using anything beyond basic text and callback buttons.

## Practical Advice

- Use reply keyboards for simple, repeated choices.
- Use inline keyboards when a button should be attached to a particular message.
- Give callback data stable, meaningful values.
- Keep callback data short and validate it before performing an action.
- Avoid assuming that every advanced button type is supported by all platforms.

## Next Step

Continue to [Getting Input](09-getting-input.md) to collect free-form responses from users.
