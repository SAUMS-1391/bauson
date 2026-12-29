# Frequently Asked Questions (FAQ)

This page answers common questions about installing, configuring, and building bots with **Bauson**.

The examples use the Bale client unless a platform is explicitly named. The same general workflow is available for Rubika and Soroush Plus, but API methods, models, keyboards, and some runtime options are platform-specific.

> **Documentation scope:** This FAQ is written for the Bauson source version `1.13.6`. Check the platform reference and the API matrix before relying on a method that may differ between messengers.

## Table of Contents

- [About Bauson](#about-bauson)
- [Installation and Imports](#installation-and-imports)
- [Bot Tokens and Configuration](#bot-tokens-and-configuration)
- [Handlers and Updates](#handlers-and-updates)
- [Filters and Commands](#filters-and-commands)
- [Sending Messages and Media](#sending-messages-and-media)
- [Getting User Input](#getting-user-input)
- [State Management](#state-management)
- [Rate Limiting and Queues](#rate-limiting-and-queues)
- [Polling, Webhooks, and Lifecycle](#polling-webhooks-and-lifecycle)
- [Files and Downloads](#files-and-downloads)
- [Errors and Troubleshooting](#errors-and-troubleshooting)
- [Project Structure and Best Practices](#project-structure-and-best-practices)

---

## About Bauson

### 1. What is Bauson?

Bauson is an async-first Python framework for building bots on supported Iranian messaging platforms. It provides a common programming style for registering handlers, filtering updates, sending messages, receiving user input, managing state, and controlling request rates.

Each platform has its own client implementation and its own API models. Bauson offers a similar workflow across platforms, but it does not make every platform API identical.

### 2. Which platforms are supported?

The source version covered by this FAQ contains three platform namespaces:

| Platform | Import namespace |
| --- | --- |
| Bale | `bauson.bale` |
| Rubika | `bauson.rubika` |
| Soroush Plus | `bauson.soroush` |

Choose the namespace that matches the bot token and platform you are targeting.

### 3. Is the API exactly the same on all platforms?

No. The main concepts are similar, but the available methods, request parameters, response models, filters, and keyboard features can differ.

For example:

- Rubika has additional input types and selection-style keyboard models.
- Bale exposes some chat, membership, forum-topic, and payment-related operations through its client.
- Soroush Plus has its own model and method definitions and should not be assumed to support every Bale or Rubika operation.

Use [`additional-notes/api-matrix.md`](additional-notes/api-matrix.md) to compare method availability, then consult the relevant platform reference for exact parameters and return models.

### 4. Which Bauson version is covered here?

The source used to prepare this FAQ declares:

```python
import bauson

print(bauson.__version__)
```

The declared version in that source is `1.13.6`. The version installed in your environment is the one printed by the code above.

### 5. Is Bauson synchronous or asynchronous?

Bauson is **async-first**. Its bot API methods are asynchronous, so call them with `await` from an asynchronous function:

```python
@bot.on_update(filters.text())
async def handle_text(update):
    await bot.reply("Message received.")
```

The dispatcher can also invoke synchronous handlers. However, asynchronous handlers are recommended whenever you call Bauson methods or perform other asynchronous work.

### 6. Can I use one project for more than one platform?

Yes. You can keep most of your application logic similar and select the platform client through its import namespace. You must still check platform-specific methods, models, keyboard types, filters, and response fields.

Do not assume that changing only the import makes every platform operation interchangeable.

---

## Installation and Imports

### 7. How do I install Bauson?

Install or upgrade the package with pip:

```bash
python -m pip install --upgrade bauson
```

To confirm that it is installed in the interpreter running your project:

```bash
python -c "import bauson; print(bauson.__version__)"
```

### 8. How should I import `BotClient`?

Import it from the platform namespace you intend to use.

**Bale:**

```python
from bauson.bale import BotClient, filters, models, keyboards, enums
```

**Rubika:**

```python
from bauson.rubika import BotClient, filters, models, keyboards, enums
```

**Soroush Plus:**

```python
from bauson.soroush import BotClient, filters, models, keyboards, enums
```

### 9. Why does `from bauson import BotClient` fail?

The root `bauson` package does not export a universal `BotClient`. Import the client from one of the platform namespaces, such as `bauson.bale` or `bauson.rubika`.

### 10. Do I need to install FastAPI and Uvicorn?

Only when you use the webhook server. The webhook implementation loads FastAPI and Uvicorn when webhook mode starts.

Install them with:

```bash
python -m pip install fastapi uvicorn
```

Polling does not require these webhook server dependencies.

### 11. How do I fix `ModuleNotFoundError: No module named 'bauson'`?

Check the Python interpreter and environment used by your project:

1. Activate the virtual environment for the project.
2. Install Bauson with that environment's interpreter.
3. Run the script with the same interpreter.

A reliable installation command is:

```bash
python -m pip install --upgrade bauson
```

Then test the import:

```bash
python -c "from bauson.bale import BotClient; print('Import successful')"
```

---

## Bot Tokens and Configuration

### 12. How do I create a bot client?

Create the client from the selected platform namespace and pass its token:

```python
from bauson.bale import BotClient

TOKEN = "YOUR_BALE_BOT_TOKEN"
bot = BotClient(TOKEN)
```

Replace the placeholder with a real token issued for the selected platform. A placeholder string is not a valid credential.

### 13. How do I keep my token private?

Do not publish a real token in source code, screenshots, logs, or public repositories. Load it from an environment variable instead:

```python
import os
from bauson.bale import BotClient

TOKEN = os.environ["BALE_BOT_TOKEN"]
bot = BotClient(TOKEN)
```

Set the environment variable in your development or deployment environment. Use a different variable name for each platform if your project manages multiple bots.

### 14. Which constructor options can I configure?

The three clients share several configuration options:

| Option | Default | Purpose |
| --- | ---: | --- |
| `use_webhook` | `False` | Selects webhook mode when the client is started |
| `global_queue_maxsize` | `5000` | Maximum size configured for the global update queue |
| `user_queue_maxsize` | `20` | Per-user queue capacity |
| `limit` | `20` | Token-bucket capacity |
| `limit_rate` | `20` | Token refill rate |
| `base_url` | Platform-specific | API base URL |
| `request_timeout` | `30.0` | HTTP request timeout in seconds |

Example:

```python
bot = BotClient(
    TOKEN,
    request_timeout=30.0,
    global_queue_maxsize=5000,
    user_queue_maxsize=20,
    limit=20,
    limit_rate=20,
)
```

The `limit` and `limit_rate` values must be positive integers. Queue sizes must also be positive.

### 15. Are there constructor options that belong to only one platform?

Yes.

- **Bale** and **Soroush Plus** accept `parse_mode` in the `BotClient` constructor.
- **Rubika** does not expose `parse_mode` in its constructor. Its constructor instead includes `persist_offset` and `offset_file` options for polling cursor persistence.

Rubika's `persist_offset` defaults to `True`. Set it to `False` to disable this persistence, or provide `offset_file` to choose a different file path.

Do not pass a platform-specific constructor option to another client unless that client's signature supports it.

### 16. Can I change the API base URL?

Each client has a `base_url` constructor parameter. The default API base URL is platform-specific:

| Platform | Default base URL |
| --- | --- |
| Bale | `https://tapi.bale.ai` |
| Rubika | `https://botapi.rubika.ir/v3` |
| Soroush Plus | `https://api.splus.ir` |

Only change it when you intentionally use a compatible API endpoint. The client builds its request URLs from this base.

---

## Handlers and Updates

### 17. How do I register a message handler?

Use `@bot.on_update(...)` and provide one or more filters:

```python
from bauson.bale import BotClient, filters

bot = BotClient(TOKEN)

@bot.on_update(filters.text())
async def handle_text(update):
    await bot.reply(f"You sent: {update.text}")
```

The handler receives an `Update` object.

### 18. What happens if I use `@bot.on_update()` without filters?

A handler registered without filters is eligible for every update that reaches the dispatcher:

```python
@bot.on_update()
async def inspect_updates(update):
    print(update)
```

Use this form for logging, debugging, or deliberately handling all update types. Check optional fields before using them.

### 19. Can I combine multiple filters in one handler?

Yes. When multiple filters are passed to one `on_update()` decorator, **all of them must match**.

```python
@bot.on_update(filters.private(), filters.text())
async def private_text(update):
    await bot.reply("This is a private text message.")
```

The example matches text updates from private chats, not every text update.

### 20. Does Bauson execute every matching handler?

No. Handlers are checked in registration order. The dispatcher executes the **first handler whose filters all match**, then stops checking later handlers for that update.

Put specific handlers before broad handlers. For example, register a `/start` handler before a general `filters.text()` handler.

### 21. Why is my command being handled by the text handler?

A command is also a text message. If a general text handler is registered first, it can match and consume the update before the command handler is checked.

Register the command handler first:

```python
@bot.on_update(filters.command("start"))
async def start(update):
    await bot.reply("Welcome!")

@bot.on_update(filters.text())
async def text_handler(update):
    await bot.reply("This is an ordinary text message.")
```

### 22. Can handlers be synchronous?

Yes. The dispatcher accepts synchronous and asynchronous handlers:

```python
@bot.on_update(filters.text())
def log_message(update):
    print(update.text)
```

For methods that perform API requests, use an asynchronous handler:

```python
@bot.on_update(filters.text())
async def reply_to_message(update):
    await bot.reply("Hello!")
```

A synchronous handler that performs slow blocking work can delay the event loop. Prefer asynchronous operations for network or I/O work.

### 23. What is an `Update` object?

An `Update` is the platform event passed to a handler. It provides convenient fields for common information, such as:

- `update.user_id`
- `update.chat_id`
- `update.chat_type`
- `update.message_id`
- `update.text`
- `update.caption`
- `update.author`
- `update.chat`
- `update.callback_query`

The exact available fields depend on the platform and update type. A field may be `None` when that event does not contain the corresponding information.

### 24. Why is `update.text` sometimes `None`?

Not every update is a text message. An update may represent a photo, document, callback query, membership event, or another platform-specific event.

Check the relevant field or use a matching filter before accessing it:

```python
@bot.on_update()
async def inspect_update(update):
    if update.text is not None:
        print(update.text)

    if update.photo is not None:
        print("A photo was received.")
```

### 25. What is the difference between `bot.reply()` and `bot.send_message()`?

Use `bot.reply()` when you want to respond in the context of the update currently being processed:

```python
@bot.on_update(filters.text())
async def reply_to_user(update):
    await bot.reply("This replies to the current message.")
```

Use `bot.send_message()` when you want to specify the destination explicitly:

```python
await bot.send_message(
    "A message for a specific chat.",
    chat_id=CHAT_ID,
)
```

When calling a method that relies on the current update context outside a handler, provide an explicit destination to a method that accepts `chat_id`.

### 26. Why do I get an error saying `chat_id` is required?

Some methods infer the chat from the active handler context when `chat_id` is omitted. That context exists while Bauson is processing an update.

Outside a handler, pass the destination explicitly:

```python
await bot.send_message(
    "Hello from a scheduled task.",
    chat_id=CHAT_ID,
)
```

`bot.reply()` is intended for the current update context; use `send_message()` when sending from a task or another part of the application without that context.

---

## Filters and Commands

### 27. How do I handle a specific command?

Use `filters.command()` without a leading slash in the command name:

```python
@bot.on_update(filters.command("start"))
async def start(update):
    await bot.reply("The /start command was received.")
```

Use `filters.command()` with no argument when you want to match command-style messages generally:

```python
@bot.on_update(filters.command())
async def any_command(update):
    print(update.text)
```

Do not write `filters.command("/start")`; the command name must be `"start"`.

### 28. Can I match a command with a regular expression?

Use `filters.regex()` or pass a pattern to `filters.text()`:

```python
@bot.on_update(filters.regex(r"^hello"))
async def hello(update):
    await bot.reply("Hello!")
```

`filters.regex(pattern)` is an alias for text-pattern matching in the platform filters.

### 29. Which filters are commonly available?

The three platform namespaces share a core set of filters, including:

- `text()`, `caption()`, `regex()`, `equals()`, `command()`
- `private()`, `group()`, `channel()`
- `photo()`, `document()`, `audio()`, `video()`, `voice()`, `animation()`, `sticker()`
- `location()`, `contact()`, `forward()`, `reply()`
- `callback_query()`, `entity()`, `is_referral()`
- `user_id(id)`, `chat_id(id)`, `at_state(manager, state)`

The full filter list is not identical across platforms. Bale and Rubika expose additional filters that are not part of the Soroush Plus filter module in this source version. Rubika also has event and endpoint-related filters.

Consult the platform-specific filter reference for the exact available names and parameters.

### 30. How do I match a specific user or chat?

Use `filters.user_id()` or `filters.chat_id()`:

```python
@bot.on_update(filters.user_id(123456))
async def only_this_user(update):
    await bot.reply("This handler matched the selected user.")
```

```python
@bot.on_update(filters.chat_id(987654))
async def only_this_chat(update):
    await bot.reply("This handler matched the selected chat.")
```

Pass the numeric identifier expected by the selected platform. Do not confuse a user ID with a chat ID.

### 31. How do I handle callback queries?

Use the callback filter:

```python
@bot.on_update(filters.callback_query())
async def handle_callback(update):
    query = update.callback_query
    await bot.answer_callback_query(query.id, text="Received")
```

To match a particular callback payload, pass it to the filter:

```python
@bot.on_update(filters.callback_query("confirm"))
async def confirm_action(update):
    await bot.answer_callback_query(
        update.callback_query.id,
        text="Confirmed",
    )
```

The exact callback model fields and keyboard payload format are platform-specific. Check the selected platform's model and keyboard reference.

---

## Sending Messages and Media

### 32. How do I send a message to a chat?

Call `send_message()` with the destination chat ID:

```python
await bot.send_message(
    "Hello!",
    chat_id=CHAT_ID,
)
```

The method is asynchronous and must be awaited.

### 33. How do I send a photo, document, or video?

The clients expose common media methods such as `send_photo()`, `send_document()`, and `send_video()`. Their accepted file inputs and optional parameters can differ between platforms.

Example shape:

```python
await bot.send_photo(
    file="images/example.jpg",
    chat_id=CHAT_ID,
    caption="An example image",
    is_local_file=True,
)
```

Check the selected platform's method reference before copying a media call into another platform. In particular, verify whether the value you pass is a local path, a platform file identifier, or another supported input.

### 34. Why does my media upload fail?

Check the following:

1. The selected method supports the media type.
2. The file input is in the format expected by that platform method.
3. A local path is marked as a local file when the method requires it.
4. The file exists and the process can read it.
5. The account and chat are allowed to receive that media type.

Media method parameters and return objects are platform-specific.

### 35. Are keyboard classes shared across platforms?

The general keyboard concepts are similar, but the actual classes and features differ. Import keyboards from the selected platform namespace:

```python
from bauson.bale import keyboards
```

Do not pass a keyboard class from one platform namespace to another unless the receiving method explicitly supports it.

Rubika includes additional selection, calendar, number-picker, text-box, and location-oriented keyboard models in this source version.

### 36. Should I use `markup` or `reply_markup`?

The client methods expose compatibility-oriented parameters, but their exact accepted values and mapping can vary by method and platform. Follow the signature and examples in the relevant platform method reference. Use keyboard objects from the same platform namespace as the client.

---

## Getting User Input

### 37. What does `bot.input()` do?

`bot.input()` sends a prompt and waits for a matching response from the same user in the expected chat. It returns the received value to the handler that called it.

```python
@bot.on_update(filters.command("name"))
async def ask_name(update):
    name = await bot.input(
        "What is your name?",
        time_out=30,
    )

    if name is None:
        await bot.reply("No response was received in time.")
        return

    await bot.reply(f"Hello, {name}!")
```

Call `input()` from an update handler with a known user ID.

### 38. What does `time_out` mean?

`time_out` is the maximum number of seconds to wait.

- The default is `10` seconds.
- A finite non-negative number sets the wait duration.
- `None` means wait without a timeout.
- When the timeout expires, `input()` returns `None`; it does not raise a timeout exception for this expected outcome.

Handle the `None` result before using the returned value.

### 39. Which input types are supported?

The accepted types differ between platforms.

| Platform | Accepted `type` values in this source |
| --- | --- |
| Bale | `text`, `image`, `document`, `video` |
| Soroush Plus | `text`, `image`, `document`, `video` |
| Rubika | `text`, `file`, `image`, `video`, `audio`, `voice`, `location`, `contact`, `sticker`, `poll`, `button`, `any` |

For Bale and Soroush Plus, `"photo"` is an alias for `"image"`. In Rubika, `"photo"` is also an alias for `"image"` and `"document"` is an alias for `"file"`.

The returned object depends on the selected type and platform model.

### 40. What is the difference between `chat_id` and `wait_for` in `input()`?

They serve different purposes:

- `chat_id` selects where the prompt message is sent.
- `wait_for` selects the chat from which the response is expected.

When both are omitted, the current handler chat is used. The response must come from the user associated with the active handler context.

### 41. Why does `input()` say it needs a user ID or handler context?

`input()` associates the waiting response with the sender and chat of the current update. It therefore needs to be called from a handler whose update has a known `user_id`.

It is not a general-purpose prompt function that can be called from an unrelated background task without supplying the required context.

### 42. Does the response received by `input()` also reach my normal handlers?

A response consumed by an active `input()` waiter is handled by that waiter instead of being dispatched to the ordinary update handlers. Design your handlers so that the same response is not expected to be processed independently by both mechanisms.

### 43. Should I use `input()` or `StateManager` for a conversation?

Use `input()` for a short interaction where one handler asks a question and waits for the next matching response.

Use `StateManager` when separate updates should advance a multi-step flow, or when different handlers need to react according to the user's current step.

See [`additional-notes/input.md`](additional-notes/input.md) and [`additional-notes/state-management.md`](additional-notes/state-management.md).

---

## State Management

### 44. What is `StateManager`?

`StateManager` is Bauson's in-memory state storage for associating a state value with a user and chat.

Import it from the shared state module:

```python
from bauson.state import StateManager

state = StateManager()
```

The state key is based on `(user_id, chat_id)`. Updates without a user ID cannot be stored.

### 45. How do I save, read, and clear a state?

Use the asynchronous methods:

```python
await state.set_state_for(update, "waiting_for_name", expire=300)

current_state = await state.get_state_for(update)

await state.clear_state_for(update)
```

`expire` is measured in seconds. Its default is `300`, and it must be a finite number greater than zero.

### 46. How do I route updates using a state filter?

Pass the manager and expected state to `filters.at_state()`:

```python
from bauson.state import StateManager
from bauson.bale import filters

state = StateManager()

@bot.on_update(filters.at_state(state, "waiting_for_name"), filters.text())
async def receive_name(update):
    await bot.reply(f"Your name is {update.text}")
    await state.clear_state_for(update)
```

The filter checks the current state asynchronously. You can omit the state argument to match updates that have any non-empty state.

### 47. Does `StateManager` save states to disk or a database?

No. The `StateManager` in this source version stores states in process memory. Its values are not automatically persisted to a database or shared between separate application processes.

If your application needs durable state across restarts or multiple bot instances, store it in an external database or shared storage system.

### 48. What does `auto_clear` do?

`StateManager(auto_clear=True)` enables its background cleanup task for expired states. Expired values are also treated as absent when retrieved.

You can disable automatic cleanup with `auto_clear=False`, but expired states will still not be returned by `get_state_for()`.

### 49. Should I close the state manager?

Yes, when you manage its lifecycle yourself. `StateManager` provides `close()` and supports asynchronous context management:

```python
async with StateManager() as state:
    # Use state inside this block.
    ...
```

For a long-running bot, arrange cleanup as part of your application's shutdown procedure.

---

## Rate Limiting and Queues

### 50. What is the difference between `limit` and `on_limit()`?

They control different things.

| Feature | Controls |
| --- | --- |
| `limit` and `limit_rate` | The client's outgoing API request rate through a token bucket |
| `on_limit()` | How often a handler is allowed to execute for a given user in a time window |

Changing one does not replace the other.

### 51. How does the client token-bucket limiter work?

The shared limiter starts with a bucket capacity set by `limit`. It replenishes tokens at `limit_rate` tokens per second. An API operation waits when no token is available.

Example:

```python
bot = BotClient(
    TOKEN,
    limit=20,
    limit_rate=20,
)
```

Both values must be positive integers.

### 52. How do I limit how often a user can trigger a handler?

Use `on_limit()` as a handler decorator:

```python
@bot.on_update(filters.command("search"))
@bot.on_limit(time=60, count=5)
async def search(update):
    await bot.reply("Search request accepted.")
```

In this example, the handler is limited to five accepted executions per user in a 60-second sliding window.

The `on_limit()` options are:

| Option | Meaning |
| --- | --- |
| `time` | Length of the time window, in seconds |
| `count` | Maximum accepted executions in that window |
| `delete_message` | Whether to attempt to delete an exceeded message |
| `text` | Warning text; `{rest_time}` is replaced with the remaining seconds |

The handler limiter stores its counters in memory. It is not a distributed rate limiter shared across multiple processes.

### 53. What happens when the platform returns HTTP 429?

A `429` response indicates that the API rate limit has been exceeded.

The implementations are not identical:

- **Bale:** retries 429 responses, using `retry_after` when available or a capped exponential delay. It raises `RateLimitError` after its retry attempts are exhausted.
- **Soroush Plus:** follows a similar retry approach and raises `RateLimitError` after its retry attempts are exhausted.
- **Rubika:** maps HTTP 429 responses to `RateLimitError`; its inspected request path does not use the same automatic 429 retry loop as Bale and Soroush Plus.

Do not add an unbounded retry loop around API methods. Handle `RateLimitError` deliberately.

### 54. What are `global_queue_maxsize` and `user_queue_maxsize`?

They configure the update-processing queues:

- `global_queue_maxsize` controls the configured capacity of the global update queue.
- `user_queue_maxsize` controls the capacity of a per-user queue.

The defaults in this source version are `5000` and `20`. Increase them only when you understand the traffic pattern and have measured a queue-capacity problem.

---

## Polling, Webhooks, and Lifecycle

### 55. What is polling?

Polling means the bot periodically requests updates from the platform API. It is the default startup mode for the clients.

For a regular Python script, the simplest entry point is:

```python
bot.run()
```

### 56. What is a webhook?

A webhook lets the platform send updates to an HTTP endpoint exposed by your application. It usually requires a publicly reachable HTTPS URL and a server that can receive the platform's requests.

Bauson's webhook implementation uses FastAPI and Uvicorn. Install these dependencies when you use webhook mode:

```bash
python -m pip install fastapi uvicorn
```

### 57. How do I choose between polling and webhooks?

Use polling when you want a straightforward setup and do not have a public HTTPS endpoint for receiving updates.

Use webhooks when your application is deployed behind a reachable HTTPS endpoint and you want the platform to deliver updates to that endpoint.

The correct choice depends on your deployment environment. Both modes require the bot process to remain available.

### 58. How do I start the bot with `run()`?

For a normal Python script:

```python
if __name__ == "__main__":
    bot.run()
```

`run()` is a synchronous entry point that manages the event loop. It is designed for use when your program does not already have a running event loop.

### 59. Why does `bot.run()` report that an event loop is already running?

`BotClient.run()` cannot be called from inside an already-running event loop. In an async application, use the asynchronous startup method instead:

```python
await bot.start()
```

Do not call `asyncio.run()` or `bot.run()` from a context that already owns the running loop.

### 60. What is the difference between `start()`, `stop()`, and `close()`?

- `start()` starts the client asynchronously. Its `polling` argument selects polling or webhook mode.
- `stop()` signals the running client to stop and wakes relevant waiters.
- `close()` performs shutdown and closes the HTTP session after stopping active work.

For manual lifecycle management, call `close()` during application shutdown.

### 61. Can I use `professional=True`?

The `run()` entry point accepts `professional=True`. It enables additional runtime diagnostics, including update and handler timing information and available process resource metrics.

Use it when investigating performance or runtime behavior. It is not required for ordinary bot operation.

### 62. Does every platform support every webhook option?

No. Webhook details are platform-specific.

In particular, the Rubika client in this source version does not support `webhook_secret` through `run()` and raises `NotImplementedError` when it is supplied. Check the selected platform's webhook implementation before relying on optional webhook parameters.

### 63. Does Rubika save the polling offset?

By default, the Rubika client enables polling cursor persistence through `persist_offset=True`. You can disable it or choose a custom path with `offset_file`.

```python
bot = BotClient(
    TOKEN,
    persist_offset=True,
    offset_file="runtime/rubika-offset.json",
)
```

This option belongs to the Rubika constructor; do not pass it to the Bale or Soroush Plus clients.

---

## Files and Downloads

### 64. What is the difference between a file ID and a download URL?

A file ID is an identifier understood by the messaging platform. A download URL is an address from which file bytes can be retrieved. A local path is a destination on your own machine or server.

A typical workflow is:

1. Read the media object from an update.
2. Obtain the file identifier.
3. Call the platform's file lookup method when required.
4. Use the returned file information to download the content.
5. Store it in an application-controlled directory.

The exact fields and response models depend on the selected platform.

### 65. Can I use `get_file()`?

The clients expose `get_file()`, but its return model differs by platform. For example, the source uses different file response models for Bale, Rubika, and Soroush Plus.

Inspect the model returned by your selected client rather than assuming that all platforms use the same attributes.

### 66. Is `download_file()` identical on every platform?

No. The method name is available in the clients, but file handling and accepted file representations differ. Rubika uses a different transfer workflow from the Bale and Soroush Plus implementations.

Consult the platform-specific download documentation before reusing a download call across clients.

### 67. Is Bauson's download handling a complete security guarantee?

No. The implementations include URL and destination validation, but the protections differ between platforms and do not replace application-level security checks.

For example, the Bale download path has additional HTTPS, credential, DNS/IP, and redirect checks. Do not assume that every platform has identical protections.

Use a controlled destination directory, treat external filenames and URLs as untrusted input, and validate downloaded content before processing it.

---

## Errors and Troubleshooting

### 68. Which error classes does Bauson define?

The shared `bauson.errors` module defines the following main exception types:

| Exception | General meaning |
| --- | --- |
| `BausonError` | Base Bauson exception |
| `APIError` | API-level failure |
| `InvalidTokenError` | Token rejected by the API |
| `AuthenticationError` | Authentication-related token error |
| `InvalidRequestError` | Invalid API request |
| `RateLimitError` | API rate limit exceeded |
| `NetworkError` | Network or transport failure |
| `MediaError` | Media-related failure |
| `UpdateError` | Update-processing failure |
| `HandlerError` | Handler-related failure |
| `FilterError` | Filter-related failure |
| `StateError` | State-related failure |
| `TimeoutError` | Bauson timeout error |

`BaleError` is also defined as an alias of `BausonError` for compatibility.

### 69. How do I catch API errors?

Import the shared exceptions and handle the cases relevant to your application:

```python
from bauson.errors import APIError, NetworkError, RateLimitError

try:
    await bot.send_message("Hello", chat_id=CHAT_ID)
except RateLimitError:
    print("The API rate limit was reached.")
except NetworkError as exc:
    print(f"Network problem: {exc}")
except APIError as exc:
    print(f"API error: {exc}")
```

`APIError` exposes `description`, `error_code`, and `payload` attributes. Some attributes may be unavailable for a particular error response.

### 70. Why does my handler fail without stopping the whole bot?

The dispatcher catches handler exceptions and logs them. It also catches filter exceptions, logs them, and treats the affected filter as a non-match.

Check the application logs or terminal output for the error details. Do not assume that an exception raised inside a handler will automatically propagate to the top-level code that started the bot.

### 71. Why does my bot receive updates but not answer?

Check these common causes:

1. The handler is registered before the bot is started.
2. The filters actually match the incoming update.
3. A previous, broader handler is not consuming the update first.
4. The handler uses `await` when calling asynchronous API methods.
5. The destination chat can be resolved, or an explicit `chat_id` is supplied.
6. The bot token belongs to the platform namespace you imported.
7. The logs do not show an API, network, or handler error.

A useful temporary diagnostic handler is:

```python
@bot.on_update()
async def inspect_all_updates(update):
    print("Update received:", update)
```

Place it carefully: because only the first matching handler runs, an unfiltered handler registered early can consume updates before your other handlers.

### 72. Why does a handler not run even though its filter looks correct?

Remember that every filter in a single `on_update()` decorator must pass. Also check the update type and optional fields: a callback event, for example, may not have ordinary message text.

Temporarily log the update and test one filter at a time. If a filter itself raises an exception, the dispatcher logs the filter error and treats that filter as a non-match.

### 73. Why does `input()` return `None`?

The wait may have expired before a matching response arrived. Check:

- Whether `time_out` is long enough for the interaction.
- Whether the expected response type matches the `type` argument.
- Whether the response came from the same user and expected chat.
- Whether the handler had a valid user ID when it called `input()`.

Remember that a timeout returns `None` normally. It is not a successful text or media response.

### 74. Why do I receive `InvalidTokenError`?

Check that:

- The token belongs to the platform you imported.
- The token is complete and has not been revoked or replaced.
- Your environment variable contains the real token, not a placeholder.
- The token has not been accidentally modified by whitespace or copying.

Never paste a real token into a public issue or support message. If a token has been exposed, revoke or rotate it through the platform's supported bot-management process.

### 75. Why do I receive `RateLimitError`?

The API may be limiting request frequency. Reduce request bursts, review the client's `limit` and `limit_rate` configuration, and avoid retrying indefinitely.

Remember that the platform-specific retry behavior differs. Bale and Soroush Plus have an automatic retry path for 429 responses in this source version; Rubika does not use the same retry loop.

### 76. Why does webhook startup fail?

Check that:

- FastAPI and Uvicorn are installed in the same environment as Bauson.
- Your webhook URL is an absolute HTTPS URL where required.
- The endpoint is reachable by the platform.
- The configured host and port are correct for your deployment.
- You are not passing an option unsupported by the selected platform.

For Rubika, `webhook_secret` is not supported by the current `run()` implementation.

### 77. Why does `StateManager` return `None`?

Possible reasons include:

- No state was stored for that user and chat.
- The update has no `user_id`.
- The state was cleared.
- The state expired.
- The update belongs to a different chat or user.

The state key includes both the user ID and chat ID. A state stored for one chat is not automatically shared with another chat.

---

## Project Structure and Best Practices

### 78. Where should I look for detailed documentation?

Use the documentation section that matches the question:

| Topic | Documentation |
| --- | --- |
| Reference index | [`reference/index.md`](reference/index.md) |
| Internal architecture | [`additional-notes/how-it-works.md`](additional-notes/how-it-works.md) |
| Client lifecycle | [`additional-notes/bot-client.md`](additional-notes/bot-client.md) |
| Handlers | [`additional-notes/handlers.md`](additional-notes/handlers.md) |
| Filters | [`additional-notes/filters.md`](additional-notes/filters.md) |
| Methods | [`additional-notes/methods.md`](additional-notes/methods.md) |
| Models | [`additional-notes/models.md`](additional-notes/models.md) |
| Keyboards | [`additional-notes/keyboards.md`](additional-notes/keyboards.md) |
| Input handling | [`additional-notes/input.md`](additional-notes/input.md) |
| State management | [`additional-notes/state-management.md`](additional-notes/state-management.md) |
| Rate limiting | [`additional-notes/rate-limiting.md`](additional-notes/rate-limiting.md) |
| File handling | [`additional-notes/downloads.md`](additional-notes/downloads.md) |
| Method availability by platform | [`additional-notes/api-matrix.md`](additional-notes/api-matrix.md) |

### 79. How should I organize a small Bauson project?

A small project can start with a single file:

```text
my-bot/
├── bot.py
└── .env
```

As the project grows, separate handlers, configuration, keyboards, and business logic into modules:

```text
my-bot/
├── main.py
├── config.py
├── handlers/
│   ├── start.py
│   └── messages.py
├── keyboards/
│   └── main.py
└── services/
    └── users.py
```

Keep the selected platform client in one clear place so that platform-specific code is easy to identify.

### 80. What should I do before deploying a bot?

Before deployment:

- Store the token in environment variables or a secret manager.
- Use the correct client namespace for the token.
- Confirm that the selected platform supports every API operation your bot needs.
- Handle `None` values in update fields and `input()` results.
- Review queue and rate-limit settings under realistic load.
- Use a persistent external store if state must survive restarts or be shared across processes.
- Shut down the client cleanly.
- Keep downloaded files in a controlled directory and validate them before use.
- Avoid logging tokens or other credentials.

### 81. How can I report a bug or request a feature?

When reporting an issue, include a minimal reproducible example, the Bauson version, the platform namespace, the Python version, and the relevant error message.

Remove bot tokens, private user data, and other secrets before sharing logs or code. For platform-specific behavior, identify the method and model involved so the issue can be investigated against the correct implementation.

---

## Final Note

Bauson provides a consistent development style across Bale, Rubika, and Soroush Plus, but the underlying platform APIs remain different. When an example in this FAQ does not match the method signature or model in your installed version, treat the installed source and the relevant platform reference as authoritative.
