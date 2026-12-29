# `bot.input()` — Complete Notes

`bot.input()` sends a prompt and waits for the next matching response from the current user/chat context.

It is useful for short request/response interactions inside a handler.

## Signature

```python
await bot.input(
    text,
    chat_id=None,
    wait_for=None,
    time_out=10,
    type="text",
)
```

| Parameter | Default | Description |
| --- | --- | --- |
| `text` | Required | Prompt text sent to the user |
| `chat_id` | `None` | Chat where the prompt is sent; defaults to current context |
| `wait_for` | `None` | Chat whose response is awaited; defaults to current context |
| `time_out` | `10` | Maximum wait duration in seconds; `None` waits indefinitely |
| `type` | `"text"` | Expected response type |

`text` must be a string. `time_out` must be a finite non-negative number or `None`.

## Supported Input Types

The current implementation accepts:

| Value | Expected update field |
| --- | --- |
| `"text"` | `update.text` |
| `"image"` | `update.photo` |
| `"photo"` | Alias for `"image"` |
| `"document"` | `update.document` |
| `"video"` | `update.video` |

Other values raise `ValueError`.

## Basic Example

```python
@bot.on_update(filters.command("name"))
async def ask_name(update):
    answer = await bot.input("What is your name?", time_out=30)

    if answer is None:
        await bot.reply("No answer arrived in time.")
        return

    await bot.reply(f"Hello, {answer}!")
```

## Timeout Semantics

If the timeout expires, `input()` returns `None`. It does not raise a timeout exception for this normal timeout outcome.

A `time_out` of `0` is valid and represents no waiting interval. `None` means wait without a time limit.

Always check for `None` before using the returned value.

## Chat Routing

By default, the prompt and response are associated with the current handler chat.

- `chat_id` controls where the prompt is sent.
- `wait_for` controls which chat's reply is awaited.

This distinction can be useful in group workflows, but it does not change the user association: the input waiter is associated with the current user context.

## Update Consumption

A matching update consumed by `input()` is marked as consumed and is not dispatched again through ordinary handlers.

The client also keeps an input backlog so that an eligible update received while the prompt handler is active can be considered by the waiting call.

Do not build two independent handlers that both expect to process the same reply if one of them is using `input()` to consume it.

## Media Input

Example for an image:

```python
photo = await bot.input(
    "Please send an image.",
    type="image",
    time_out=60,
)

if photo is None:
    await bot.reply("No image received.")
else:
    await bot.reply("Image received.")
```

The returned object is the platform's media representation. Inspect the platform model for its file ID and metadata fields.

## Constraints and Edge Cases

- `input()` needs a current user context; call it from an update handler with a known user ID.
- The default destination is inferred from the active handler context.
- `chat_id` and `wait_for` are not interchangeable.
- A response from a different user is not the expected response for the current waiter.
- The result depends on the selected input type and platform model.
- The method is intended for one waiting interaction, not a complete multi-step state machine.

## `input()` vs `StateManager`

| Use `input()` when… | Use `StateManager` when… |
| --- | --- |
| One handler can ask and wait | Separate updates should advance a flow |
| A short timeout is acceptable | State should be checked by later handlers |
| The next matching response is enough | You need named steps and explicit transitions |
| The interaction is immediate | The flow may span time or multiple events |

See [State Management](state-management.md) for state storage and expiration.
