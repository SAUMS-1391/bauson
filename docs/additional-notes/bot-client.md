# BotClient

`BotClient` is the main entry point for interacting with a messenger. Import it from the namespace of the platform you are targeting.

## Import Paths

```python
from bauson.bale import BotClient
```

```python
from bauson.rubika import BotClient
```

```python
from bauson.soroush import BotClient
```

## Constructor Overview

All three constructors accept a bot token and expose the main runtime controls. Their complete signatures are not identical.

| Option | Bale | Rubika | Soroush Plus |
| --- | --- | --- | --- |
| `token` | Required | Required | Required |
| `use_webhook` | `False` | `False` | `False` |
| `global_queue_maxsize` | `5000` | `5000` | `5000` |
| `user_queue_maxsize` | `20` | `20` | `20` |
| `limit` | `20` | `20` | `20` |
| `limit_rate` | `20` | `20` | `20` |
| `base_url` | Bale API base | Rubika API base | Soroush API base |
| `request_timeout` | `30.0` | `30.0` | `30.0` |
| `parse_mode` | Yes | Not in constructor | Yes |

Rubika additionally exposes offset persistence options in its constructor. Bale and Soroush Plus expose their own platform-specific configuration. See each platform reference for the exact signature.

### Token validation

The token must be a non-empty string. Placeholder-like token values are rejected. Do not place a real token in source control.

### Custom API base URL

Each constructor accepts a `base_url` beginning with `http://` or `https://`. Use a custom base only when you intentionally target a compatible API endpoint, proxy, or test environment.

## Synchronous Runtime: `run()`

Use `run()` in a regular Python script:

```python
bot = BotClient(TOKEN)

@bot.on_update()
async def handler(update):
    await bot.reply("Hello")

bot.run()
```

`run()` creates and manages an event loop for the bot. It is not intended to be called from inside an already-running event loop.

If an event loop is already running, the client raises a `RuntimeError` and directs the application to use `await bot.start()`.

## Asynchronous Runtime: `start()`

Use `start()` when your application owns the event loop:

```python
import asyncio

async def main():
    async with BotClient(TOKEN) as bot:
        @bot.on_update()
        async def handler(update):
            await bot.reply("Hello")

        await bot.start()

asyncio.run(main())
```

The clients support asynchronous context management. Exiting the `async with` block closes the client.

## Lifecycle Methods

| Method | Role |
| --- | --- |
| `start(polling=True, **kwargs)` | Start polling or webhook-oriented runtime according to configuration |
| `stop()` | Signal the running client to stop |
| `close()` | Stop background work and close the HTTP session |
| `run(...)` | Synchronous wrapper around the async runtime |

`close()` is the cleanup operation to use when the client is no longer needed.

## Polling

Polling asks the messenger API for updates. It is convenient for local development and deployments that do not expose a public HTTPS endpoint.

The polling loop uses the platform's update-fetching method and advances its offset according to the client implementation.

## Webhooks

Webhook mode receives updates through an HTTP server. The runtime uses FastAPI and Uvicorn when starting the built-in webhook server.

Install the optional packages when using this mode:

```bash
python -m pip install fastapi uvicorn
```

The webhook URL must be publicly reachable over HTTPS and configured with the messenger.

### Platform differences

- Bale exposes `set_webhook(url)` and accepts a webhook secret in the built-in runtime configuration.
- Rubika maps a common `set_webhook(url)` helper to its endpoint-specific registration workflow. Its API also exposes `update_bot_endpoints()`.
- Soroush Plus exposes its own `set_webhook()` parameters, including optional certificate and connection settings. Its built-in runtime supports a webhook secret path segment.

Do not assume that one platform's webhook options can be copied unchanged to another.

## Request Timeout and Queue Settings

`request_timeout` configures the HTTP client timeout. Queue limits control pending work, not HTTP request duration.

Use conservative values first. Tune only after observing actual request latency, update volume, and memory use.

## Context Manager

The recommended pattern for an application with a managed event loop is:

```python
async with BotClient(TOKEN) as bot:
    await bot.start()
```

The context manager invokes `close()` on exit, including when the block exits because of an exception.

## Common Mistakes

### Calling `run()` inside `asyncio.run()`

Incorrect:

```python
async def main():
    bot.run()
```

Correct:

```python
async def main():
    await bot.start()
```

### Forgetting to close a manually managed client

If you create a client outside an async context manager, call `await bot.close()` during shutdown.

### Treating polling and webhook as interchangeable

They are different delivery mechanisms and have different deployment requirements. Choose one deliberately.
