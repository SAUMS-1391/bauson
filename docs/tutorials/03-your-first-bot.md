# 03. Your First Bot

In this lesson, you will create a bot that responds to `/start` and echoes ordinary text messages.

The example uses Bale. The same overall structure is available through the Rubika and Soroush Plus namespaces, subject to each platform's API support.

## Create the Project File

Create a file named `bot.py`.

### Import the client

```python
from bauson.bale import BotClient, filters
```

### Add the bot token

```python
TOKEN = "YOUR_BALE_BOT_TOKEN"
```

Replace the placeholder with your own token. Do not share the token or commit it to a public repository.

## Create the Bot Client

```python
bot = BotClient(TOKEN)
```

The `BotClient` constructor accepts the token and optional settings such as queue sizes, request timeout, and request rate limits. The defaults are appropriate for a first experiment.

## Register the First Handler

Use `filters.command("start")` to match the `/start` command.

```python
@bot.on_update(filters.command("start"))
async def start(update):
    await bot.send_message(
        "Hello! Your Bauson bot is running.",
        chat_id=update.chat_id,
    )
```

The handler receives an `Update` object. `update.chat_id` identifies the chat that produced the update.

## Add an Echo Handler

```python
@bot.on_update(filters.text())
async def echo(update):
    await bot.reply(f"You said: {update.text}")
```

`bot.reply()` sends a reply to the message currently being processed. It uses the current update context, so call it from inside an update handler.

## Start the Bot

Add this line at the end of `bot.py`:

```python
bot.run()
```

`run()` is a synchronous entry point that creates and manages an event loop. Call it from a normal Python script, not from inside an already-running event loop.

## Complete Example

```python
from bauson.bale import BotClient, filters

TOKEN = "YOUR_BALE_BOT_TOKEN"

bot = BotClient(TOKEN)


@bot.on_update(filters.command("start"))
async def start(update):
    await bot.send_message(
        "Hello! Your Bauson bot is running.",
        chat_id=update.chat_id,
    )


@bot.on_update(filters.text())
async def echo(update):
    await bot.reply(f"You said: {update.text}")


bot.run()
```

## Run the Project

From the directory containing `bot.py`, run:

```bash
python bot.py
```

Open the selected messenger, send `/start` to your bot, and then send a regular text message.

## Understand the Handler Order

Bauson checks registered handlers in registration order. When a handler's filters match, that handler is called and the update is not passed to later handlers in the same dispatch cycle.

This is why the `/start` handler is registered before the general text handler. A command is also text, so a broad text handler placed first could consume it.

## Next Step

Continue to [Handling Updates](04-handling-updates.md) to learn which properties are available on the `Update` object.
