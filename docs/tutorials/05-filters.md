# 05. Filters

Filters decide whether an incoming update should be handled by a particular function.

Bauson exposes filter factories through the platform package:

```python
from bauson.bale import BotClient, filters
```

## Use a Filter with `on_update()`

Pass a filter to the update decorator:

```python
@bot.on_update(filters.command("start"))
async def start(update):
    await bot.reply("Welcome!")
```

The expression `filters.command("start")` creates a callable filter. The command name is written without the leading slash.

## Common Filters

The following filter names are available in all three platform filter modules:

| Filter | What it checks |
| --- | --- |
| `text()` | The update contains text |
| `text(pattern)` | Text matches a regular expression pattern |
| `caption()` | The update has a caption |
| `caption(pattern)` | Caption matches a pattern |
| `private()` | The update belongs to a private chat |
| `group()` | The update belongs to a group |
| `channel()` | The update belongs to a channel |
| `command()` | The update contains a command |
| `command("start")` | The update contains `/start` |
| `equals("hello")` | Text equals the supplied string |
| `regex(pattern)` | Text matches the supplied regular expression |
| `callback_query()` | The update contains a callback query |
| `callback_query("key")` | Callback data matches the supplied value |
| `photo()` | The update contains a photo |
| `video()` | The update contains a video |
| `document()` | The update contains a document |
| `audio()` | The update contains audio |
| `user_id(123)` | The update is associated with the supplied user ID |
| `chat_id(123)` | The update is associated with the supplied chat ID |
| `at_state(manager, "step")` | The stored state matches the supplied value |

The exact meaning of a media filter follows the selected platform's update model. See the filter reference for full details and additional platform-specific filters.

## Combine Filters in the Decorator

When multiple filters are passed to `on_update()`, they are evaluated as an AND condition.

```python
@bot.on_update(filters.private(), filters.command("start"))
async def private_start(update):
    await bot.reply("The /start command was sent in a private chat.")
```

The handler runs only when both filters match.

## Combine Filter Objects

Filter objects support logical operators.

### AND: `&`

```python
private_text = filters.private() & filters.text()

@bot.on_update(private_text)
async def handle_private_text(update):
    await bot.reply("Private text received.")
```

### OR: `|`

```python
media = filters.photo() | filters.video()

@bot.on_update(media)
async def handle_media(update):
    await bot.reply("Media received.")
```

### NOT: `~`

```python
not_a_command = ~filters.command()

@bot.on_update(not_a_command, filters.text())
async def handle_non_command_text(update):
    await bot.reply("This text is not a command.")
```

Use parentheses when a combined expression becomes difficult to read.

## Use Regular Expressions

A string pattern is compiled as a regular expression.

```python
@bot.on_update(filters.text(r"^hello"))
async def hello_message(update):
    await bot.reply("The message starts with hello.")
```

For more complex patterns, you can pass a compiled regular expression object.

## Filter Availability Across Platforms

The basic filters listed above are shared by Bale, Rubika, and Soroush Plus. Other filters are platform-specific.

Examples of filters present in some platform modules but not all include:

- Membership and administrator checks such as `is_joined()`, `is_admin()`, and related filters.
- Bale-specific event filters such as `new_member()`, `left_member()`, and payment-related filters.
- Rubika-specific event filters such as `inline_query()`, `selection_item()`, `selection_search()`, and endpoint/event filters.

Do not assume that a filter available in one namespace also exists in the others. Check the support matrix before switching platforms.

## Important Dispatch Rule

Bauson checks handlers in registration order and dispatches an update to the first matching handler. Register specific filters before general filters.

## Next Step

Continue to [Sending Messages](06-sending-messages.md) to learn how to respond after an update passes your filters.
