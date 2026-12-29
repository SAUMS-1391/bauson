# 09. Getting Input

A bot often needs to ask a question and wait for the user's next response. Bauson provides `bot.input()` for this workflow.

## Basic Text Input

Call `input()` from inside an update handler:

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

    await bot.reply(f"Nice to meet you, {name}!")
```

By default, the prompt and expected response are associated with the current chat and user.

## Understand the Parameters

The public signature is:

```python
await bot.input(
    text,
    chat_id=None,
    wait_for=None,
    time_out=10,
    type="text",
)
```

| Parameter | Purpose |
| --- | --- |
| `text` | Prompt to send before waiting |
| `chat_id` | Chat where the prompt should be sent; defaults to the current chat |
| `wait_for` | Chat whose response should be awaited; defaults to the current chat |
| `time_out` | Maximum wait in seconds; `None` means wait without a time limit |
| `type` | Expected response type |

The current source accepts these input types:

- `"text"`
- `"image"` (and `"photo"` as an alias)
- `"document"`
- `"video"`

The returned value depends on the expected response type and platform update model.

## Handle a Timeout

A timeout is a normal result. It does not raise an exception; `input()` returns `None` and the current handler continues.

```python
answer = await bot.input("Send your answer:", time_out=20)

if answer is None:
    await bot.reply("The time limit expired.")
else:
    await bot.reply("Your response was received.")
```

## Wait for an Image

```python
@bot.on_update(filters.command("sendphoto"))
async def request_photo(update):
    photo = await bot.input(
        "Please send an image.",
        type="image",
        time_out=60,
    )

    if photo is None:
        await bot.reply("No image was received.")
        return

    await bot.reply("Image received.")
```

The exact returned media object follows the selected platform model. Use the relevant `models` reference to inspect its fields.

## Separate Prompt Destination and Response Chat

In group-oriented flows, `chat_id` and `wait_for` serve different purposes:

- `chat_id` selects where the prompt is sent.
- `wait_for` selects the chat whose reply is awaited.

By default, both use the current chat context. Use explicit values only when your flow needs a different destination or response chat.

## Important Constraints

- Call `input()` while processing an update that has a known user ID.
- The response is associated with the same sender and selected chat.
- A response consumed by `input()` is not dispatched again through ordinary update handlers.
- Use a reasonable timeout for flows that should not wait indefinitely.
- When using media input, validate the received file before processing it.

## When to Use `input()` or `StateManager`

Use `input()` when one handler can ask a question and wait for the next answer.

Use `StateManager` when the conversation has multiple independent steps, must survive across separate updates, or needs explicit state checks. See [Multi-step Flows](10-multi-step-flows.md).

## Next Step

Continue to [Multi-step Flows](10-multi-step-flows.md) to manage longer conversations using explicit user state.
