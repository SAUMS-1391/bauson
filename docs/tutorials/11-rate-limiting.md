# 11. Rate Limiting

Rate limiting protects your bot from excessive traffic and helps control outgoing API request frequency.

The current Bauson clients expose two distinct mechanisms:

1. A client-level request limiter.
2. The `on_limit()` decorator for limiting a handler per user.

## Client-Level Request Limiter

The `BotClient` constructor accepts `limit` and `limit_rate`.

```python
bot = BotClient(
    TOKEN,
    limit=20,
    limit_rate=20,
)
```

The client uses an internal token-bucket limiter for outgoing API operations.

### Understand the settings

| Parameter | Meaning |
| --- | --- |
| `limit` | Initial token capacity |
| `limit_rate` | Token refill rate per second |

Both values must be positive integers. The default values in the current client constructors are `20` and `20`.

This mechanism controls outgoing requests made through the client. It is separate from the number of incoming messages a user can send.

## Limit a Handler with `on_limit()`

Use `on_limit()` to limit how often a user can trigger a handler.

```python
@bot.on_update(filters.text())
@bot.on_limit(time=60, count=5)
async def limited_text(update):
    await bot.reply("Your message was accepted.")
```

The decorator settings above allow up to five accepted handler executions for a user during a 60-second window.

### Parameters

| Parameter | Default | Meaning |
| --- | ---: | --- |
| `time` | `60` | Time window in seconds |
| `count` | `5` | Maximum accepted calls in that window |
| `delete_message` | `False` | Whether to try deleting an over-limit message |
| `text` | Built-in warning | Warning text; `{rest_time}` is replaced with the remaining time in seconds |

## Decorator Order Matters

Keep `@bot.on_update(...)` above `@bot.on_limit(...)`:

```python
@bot.on_update(filters.command("action"))
@bot.on_limit(time=30, count=3)
async def action(update):
    await bot.reply("Action accepted.")
```

The outer `on_update()` decorator registers the function returned by `on_limit()`. Reversing the order can register the undecorated handler and bypass the intended limit.

## Customize the Warning

```python
@bot.on_update(filters.command("submit"))
@bot.on_limit(
    time=60,
    count=3,
    text="Please wait {rest_time} seconds before trying again.",
)
async def submit(update):
    await bot.reply("Your request was accepted.")
```

## Delete Over-Limit Messages

```python
@bot.on_update(filters.text())
@bot.on_limit(
    time=30,
    count=4,
    delete_message=True,
)
async def limited_handler(update):
    await bot.reply("Message accepted.")
```

The decorator makes a delete attempt only when the update has a message ID. Whether deletion succeeds depends on the messenger's permissions and API support.

## Important Behavior

- The handler limit is tracked per user ID.
- Updates without a user ID bypass the per-user counter.
- When the limit is exceeded, the wrapped handler is not executed.
- The warning is sent once when the user first exceeds the limit; the user can receive another warning after returning below the threshold.
- The handler limit is in-memory and is not a persistent, cross-process rate-limit store.

## Choose the Right Mechanism

| Requirement | Mechanism |
| --- | --- |
| Control outgoing API request frequency | `BotClient(limit=..., limit_rate=...)` |
| Limit how often a user triggers a handler | `@bot.on_limit(...)` |
| Enforce a global limit across multiple bot processes | An external shared rate-limit store, implemented by your application |

## Next Step

Continue to [Running Your Bot](12-running-your-bot.md) to choose polling or webhook mode and close your client cleanly.
