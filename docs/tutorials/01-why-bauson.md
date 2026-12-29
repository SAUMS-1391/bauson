# 01. Why Bauson?

Bauson is an asynchronous Python package for building bots on **Bale**, **Rubika**, and **Soroush Plus**.

Its main goal is to provide a consistent development style while keeping each messenger's native API behavior available where appropriate.

## What Bauson Provides

### A platform-specific client with a familiar interface

Each platform has its own package namespace and `BotClient`:

```python
from bauson.bale import BotClient
```

```python
from bauson.rubika import BotClient
```

```python
from bauson.soroush import BotClient
```

The client for each platform exposes familiar operations such as registering update handlers, sending messages, and starting the bot.

### Update handlers

Use `@bot.on_update(...)` to register a function that processes an incoming update.

```python
@bot.on_update()
async def handle_update(update):
    print(update.text)
```

A handler can be synchronous or asynchronous. Since bot operations are usually asynchronous, `async def` is the recommended style.

### Composable filters

Bauson includes filter factories for common update types and conditions.

```python
@bot.on_update(filters.command("start"))
async def start(update):
    await bot.reply("Welcome!")
```

Filters can be passed to the decorator or combined with `&`, `|`, and `~`. The available filter set is not identical on every platform.

### Message and media helpers

The clients provide methods for common bot operations, including sending messages and supported media types. The exact arguments and availability depend on the selected platform.

### Runtime and request management

The current clients include internal request limiting and update-processing queues. The constructor exposes queue and request-limit settings for applications that need to tune their behavior.

## How a Bauson Bot Works

A typical bot follows this sequence:

1. Import the client and filters for one messenger.
2. Create a `BotClient` with the platform's token.
3. Register one or more update handlers.
4. Start the bot with polling or configure webhook mode.
5. Process updates and call the relevant API methods.

```text
Incoming update
      |
      v
  Update client
      |
      v
  Registered filters
      |
      v
  Matching handler
      |
      v
  Bot API operation
```

## What Bauson Does Not Hide

### Platform differences still matter

A shared method name does not guarantee that every argument or API operation is supported everywhere. Some methods are compatibility helpers; others are native to a specific messenger.

### Update models can contain platform-specific data

Common convenience properties make everyday handling easier, but nested model attributes can differ. Check the platform model reference when accessing less common fields.

### State is an explicit application concern

Bauson provides `StateManager` for storing per-user, per-chat state with expiration. It does not automatically design the conversation flow for your application.

## When Should You Use Bauson?

Bauson is useful when you want to:

- Build an asynchronous bot with Python.
- Use a consistent handler and filter style.
- Work with one of the supported messengers.
- Keep application logic organized and make later platform changes easier.

## Next Step

Continue to [Installation and Imports](02-installation-and-import.md) to install the package and import the client for your messenger.
