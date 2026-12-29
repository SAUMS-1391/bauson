# 04. Handling Updates

An **update** represents an event received by your bot. It may contain a message, an edited message, a callback query, or another platform-specific event.

Bauson converts incoming platform data into an `Update` model and passes it to matching handlers.

## Register an Update Handler

A handler is registered with `@bot.on_update(...)`.

```python
@bot.on_update()
async def handle_every_update(update):
    print(update)
```

The decorator accepts zero or more filter callables. If no filters are provided, the handler is eligible for every update that reaches the dispatcher.

## Common Update Properties

The clients expose a set of convenient top-level properties for common operations.

| Property | Purpose |
| --- | --- |
| `update.user_id` | ID of the user associated with the update, when available |
| `update.chat_id` | ID of the chat associated with the update, when available |
| `update.chat_type` | Type of the chat, when available |
| `update.message_id` | ID of the associated message, when available |
| `update.text` | Message text, when available |
| `update.caption` | Media caption, when available |
| `update.author` | Sender model |
| `update.chat` | Chat model |
| `update.callback_query` | Callback-query model, when the update represents a callback |

Not every update has every property populated. For example, a callback update may not contain ordinary message text.

## Check for Optional Values

Do not assume every update contains text or a message ID.

```python
@bot.on_update()
async def inspect_update(update):
    if update.text is not None:
        print("Text:", update.text)

    if update.user_id is not None:
        print("User:", update.user_id)

    if update.chat_id is not None:
        print("Chat:", update.chat_id)
```

Checking for `None` avoids treating non-message events as ordinary text messages.

## Work with the Current Message

Inside a handler, use `bot.reply()` when the response should reply to the current message.

```python
@bot.on_update(filters.text())
async def reply_to_text(update):
    await bot.reply(f"Received: {update.text}")
```

Use `send_message()` when you need to select the destination explicitly:

```python
await bot.send_message(
    "A message for this chat.",
    chat_id=update.chat_id,
)
```

## Synchronous and Asynchronous Handlers

The dispatcher accepts synchronous and asynchronous handlers. Asynchronous handlers are recommended when calling Bauson methods.

```python
@bot.on_update(filters.text())
async def asynchronous_handler(update):
    await bot.reply("This handler can await Bauson methods.")
```

A synchronous handler can inspect data without awaiting an API operation:

```python
@bot.on_update(filters.text())
def log_text(update):
    print(update.text)
```

## Handler Matching and Dispatch Order

### Filters are evaluated in order

For one handler, all filters passed to `on_update()` must match.

```python
@bot.on_update(filters.private(), filters.text())
async def private_text(update):
    await bot.reply("This is a private text message.")
```

### The first matching handler is used

Handlers are checked in registration order. After a matching handler is selected, later handlers are not called for that same dispatch cycle.

Place narrow handlers, such as command handlers, before broad handlers, such as `filters.text()`.

## Platform-Specific Model Data

The common properties are intended to make everyday code easier, but nested objects can differ between Bale, Rubika, and Soroush Plus. For platform-specific fields, consult the matching model definitions in the unified API reference.

## Next Step

Continue to [Filters](05-filters.md) to route only the updates your handler is designed to process.
