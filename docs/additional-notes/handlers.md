# Handlers

Handlers are functions registered to process incoming updates. The client stores each handler with its filter set and evaluates registered handlers in order.

## `on_update()`

Signature pattern:

```python
@bot.on_update(*filter_funcs)
async def handler(update):
    ...
```

The decorator accepts zero or more callable filters.

### No filters

```python
@bot.on_update()
async def inspect(update):
    print(update)
```

A handler with no filters is eligible for any update reaching the dispatcher.

### One filter

```python
@bot.on_update(filters.command("start"))
async def start(update):
    await bot.reply("Welcome")
```

### Multiple filters

```python
@bot.on_update(filters.private(), filters.text())
async def private_text(update):
    await bot.reply(update.text)
```

Separate filters on one handler are all required to match.

## Matching and Ordering

### Registration order is significant

The first handler whose filters match is selected. Later handlers are not automatically called for the same update.

Register specific handlers before broad ones:

```python
@bot.on_update(filters.command("start"))
async def start(update):
    await bot.reply("Started")

@bot.on_update(filters.text())
async def text_handler(update):
    await bot.reply("Text received")
```

### Handler functions may be synchronous or asynchronous

The runtime can invoke ordinary functions and await returned awaitables. Use `async def` when calling Bauson methods.

## `on_limit()`

`on_limit()` wraps a handler with a per-user time-window limit.

```python
@bot.on_update(filters.text())
@bot.on_limit(time=60, count=5)
async def limited_text(update):
    await bot.reply("Accepted")
```

Parameters:

| Parameter | Default | Meaning |
| --- | ---: | --- |
| `time` | `60` | Window duration in seconds |
| `count` | `5` | Maximum accepted calls in the window |
| `delete_message` | `False` | Attempt to delete an over-limit message |
| `text` | Persian warning string | Warning message; `{rest_time}` is substituted |

`time` must be a finite positive number. `count` must be a positive integer. `delete_message` must be a boolean and `text` must be a string.

### Decorator order

Keep `on_update()` outermost and `on_limit()` immediately inside it:

```python
@bot.on_update(filters.command("submit"))
@bot.on_limit(time=30, count=3)
async def submit(update):
    await bot.reply("Submitted")
```

This ensures the registered handler is the rate-limited wrapper.

### Per-user behavior

The decorator tracks timestamps by `update.user_id`. Updates without a user ID bypass the per-user counter.

When a user exceeds the limit:

- The wrapped handler is not called.
- A warning is attempted on the first over-limit event in that exceeded period.
- If `delete_message=True` and a message ID exists, deletion is attempted.
- Failures while sending the warning or deleting the message are logged.

The handler counter is in memory. It is not shared between processes and is not durable across restarts.

## Handler Context and Replies

While a handler runs, Bauson tracks the current update context. This enables helpers such as:

```python
await bot.reply("Response to the current message")
```

Outside a handler, provide `chat_id` explicitly to methods that need a destination.

## Filter and Handler Errors

A filter must be callable. Passing a non-callable filter raises `TypeError` during registration.

Errors during filter evaluation or handler execution are handled by the runtime's error logging path. Use application-level `try`/`except` around operations that need custom recovery.

## Recommended Handler Design

- Keep each handler focused on one responsibility.
- Put narrow filters before broad filters.
- Validate external input.
- Avoid blocking synchronous I/O inside async handlers.
- Use a background task/job system for expensive operations.
- Do not assume every update contains a message, text, user ID, or chat ID.
