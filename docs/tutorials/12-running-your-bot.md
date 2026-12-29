# 12. Running Your Bot

After registering handlers, the client must be started so it can receive updates.

Bauson provides a synchronous `run()` entry point and asynchronous lifecycle methods.

## Polling

Polling is the default runtime mode.

### Use the synchronous entry point

For a standard Python script:

```python
from bauson.bale import BotClient, filters

bot = BotClient("YOUR_BALE_BOT_TOKEN")


@bot.on_update(filters.command("start"))
async def start(update):
    await bot.reply("The bot is online.")


bot.run()
```

`run()` creates an event loop for the bot. Call it from a normal script where an event loop is not already running.

## Use the Asynchronous Lifecycle

When your application already uses `asyncio`, use `start()` instead of `run()`.

```python
import asyncio
from bauson.bale import BotClient, filters


async def main():
    async with BotClient("YOUR_BALE_BOT_TOKEN") as bot:

        @bot.on_update(filters.command("start"))
        async def start(update):
            await bot.reply("The bot is online.")

        await bot.start()


if __name__ == "__main__":
    asyncio.run(main())
```

`start()` runs until the bot is stopped. The asynchronous context manager closes the client when the block exits.

Do not call `bot.run()` from inside an active event loop. The client raises a runtime error and instructs you to use `await bot.start()`.

## Stop and Close

The clients expose:

- `await bot.stop()` to request that the running client stop.
- `await bot.close()` to stop background work and close the HTTP session.

Use the asynchronous context manager when possible:

```python
async with BotClient(TOKEN) as bot:
    await bot.start()
```

The context manager calls the client's close operation when the block exits.

## Webhook Mode

Webhook mode lets the messenger send updates to an HTTP endpoint hosted by your application.

The current implementations use FastAPI and Uvicorn for the local webhook server.

### Configure the client

```python
bot = BotClient(
    TOKEN,
    use_webhook=True,
)
```

### Run with a public HTTPS URL

```python
bot.run(
    webhook_url="https://example.com",
    webhook_path="/webhook",
    host="0.0.0.0",
    port=8000,
)
```

The application must be reachable at the configured public HTTPS address, and the local host and port must be reachable by your deployment environment.

Install the optional server packages when using webhook mode:

```bash
python -m pip install fastapi uvicorn
```

### Webhook differences

Webhook registration and options are platform-specific.

- Bale supports a webhook secret option in its current client implementation.
- Soroush Plus supports a webhook secret path segment in its current client implementation.
- Rubika's current implementation does not support the same `webhook_secret` option.

Rubika also has platform-specific webhook endpoint types. See the Rubika reference for its webhook configuration.

## Polling or Webhook?

| Mode | Useful when |
| --- | --- |
| Polling | Developing locally or running a bot without a public webhook endpoint |
| Webhook | Deploying behind a public HTTPS endpoint that can receive messenger requests |

Choose one mode based on your deployment environment and the messenger's requirements.

## Deployment Checklist

- Store the token outside source code.
- Keep the process running under a process manager or hosting service.
- Configure the correct platform and runtime mode.
- Install webhook dependencies only when using webhook mode.
- Ensure the configured webhook URL is publicly reachable over HTTPS.
- Capture application logs and monitor errors.
- Close the client during graceful shutdown.

## Next Step

Continue to [Switching Platforms](13-switching-platforms.md) to learn what changes when moving a bot from one messenger to another.
