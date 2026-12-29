# 14. Building a Mini Bot

This final lesson combines the main concepts from the tutorial series into a small help bot.

The bot will:

- Respond to `/start`.
- Show help for `/help`.
- Answer `/about`.
- Ask a question after `/ask`.
- Echo other text messages.
- Apply a per-user handler limit to the general text handler.

The example uses Bale. To target Rubika or Soroush Plus, change the import and token, then verify the methods and filters against that platform's support table.

## Project Layout

```text
mini-bot/
├── bot.py
└── requirements.txt
```

A minimal `requirements.txt` can contain:

```text
bauson
```

Install it with:

```bash
python -m pip install -r requirements.txt
```

## Complete Bot

Create `bot.py`:

```python
import os

from bauson.bale import BotClient, filters


TOKEN = os.environ["BALE_BOT_TOKEN"]

bot = BotClient(TOKEN)


@bot.on_update(filters.command("start"))
async def start(update):
    await bot.send_message(
        "Hello! I am a small Bauson help bot. Send /help to see what I can do.",
        chat_id=update.chat_id,
    )


@bot.on_update(filters.command("help"))
async def help_command(update):
    await bot.reply(
        "Available commands:\\n"
        "/start - Start the bot\\n"
        "/help - Show this help message\\n"
        "/about - Learn about this bot\\n"
        "/ask - Ask a question"
    )


@bot.on_update(filters.command("about"))
async def about(update):
    await bot.reply(
        "This example demonstrates Bauson's update handlers, filters, "
        "message helpers, input flow, and rate limiting."
    )


@bot.on_update(filters.command("ask"))
async def ask(update):
    question = await bot.input(
        "What would you like to ask?",
        time_out=60,
    )

    if question is None:
        await bot.reply("The question timed out. Send /ask to try again.")
        return

    await bot.reply(f"You asked: {question}")


@bot.on_update(filters.text())
@bot.on_limit(time=60, count=5)
async def echo(update):
    await bot.reply(f"You said: {update.text}")


bot.run()
```

## Configure the Token

Set the environment variable before starting the bot.

On Windows PowerShell:

```powershell
$env:BALE_BOT_TOKEN = "YOUR_BALE_BOT_TOKEN"
python bot.py
```

On macOS or Linux:

```bash
export BALE_BOT_TOKEN="YOUR_BALE_BOT_TOKEN"
python bot.py
```

Do not place a real token directly in a public source file.

## Understand the Example

### Command handlers

The `/start`, `/help`, `/about`, and `/ask` handlers use `filters.command()` to match specific commands.

### Input flow

The `/ask` handler calls `bot.input()` and waits for the next text response from the same user in the current chat. If the wait expires, the method returns `None`.

### Rate-limited echo

The echo handler uses `on_limit()` to accept a limited number of messages from each user during a time window.

### Handler order

Command handlers are registered before the general text handler. This matters because the first matching handler receives the update.

## Test the Bot

Try these interactions:

| Action | Expected behavior |
| --- | --- |
| Send `/start` | The bot greets you |
| Send `/help` | The bot lists its commands |
| Send `/about` | The bot describes the example |
| Send `/ask` | The bot asks for a question and waits |
| Send ordinary text | The bot echoes the text |
| Send many messages quickly | The echo handler applies its per-user limit |

## Suggested Improvements

After the basic bot works, extend it carefully:

- Add a reply keyboard for common actions.
- Add a state-based flow for collecting multiple fields.
- Validate user input before saving it.
- Add platform-specific media handling.
- Move application settings into environment variables.
- Add tests for your own business logic.

## Final Notes

This example is intentionally small. A production bot should also consider error handling, logging, data persistence, deployment, and the API limits of its selected messenger.

You have now covered the main Bauson workflow: create a client, filter updates, handle messages, collect input, manage traffic, and run the bot.
