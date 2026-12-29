# 06. Sending Messages

Text messages are the most common way for a bot to communicate with users.

This lesson covers the shared message workflow. Always check the selected platform's method reference for the full list of arguments and support details.

## Send a Message

Use `send_message()` to send text to a chat.

```python
await bot.send_message(
    "Hello from Bauson!",
    chat_id=123456789,
)
```

The first argument is the message text. `chat_id` identifies the destination.

Inside an update handler, the current chat ID is available from the update:

```python
@bot.on_update(filters.command("hello"))
async def hello(update):
    await bot.send_message(
        "Hello!",
        chat_id=update.chat_id,
    )
```

## Reply to the Current Message

Use `reply()` when you are responding to the update currently being handled.

```python
@bot.on_update(filters.text())
async def echo(update):
    await bot.reply(f"You said: {update.text}")
```

`reply()` relies on the current handler context. Calling it outside an update handler does not provide the current message context.

## Reply with `send_message()`

You can also reply explicitly by passing the current message ID.

```python
@bot.on_update(filters.text())
async def explicit_reply(update):
    await bot.send_message(
        "This is a reply.",
        chat_id=update.chat_id,
        reply_to_message_id=update.message_id,
    )
```

This form is useful when you need to control the destination or reply target directly.

## Edit a Message

The clients expose message-editing methods, but the supported arguments vary by messenger.

A common text-editing pattern is:

```python
await bot.edit_message_text(
    message_id=message_id,
    text="Updated text",
    chat_id=chat_id,
)
```

Bauson also exposes compatibility helpers such as `edit_message()` where implemented. Check the method reference for the selected platform before choosing an editing method.

## Delete a Message

Use `delete_message()` where the selected platform supports it:

```python
await bot.delete_message(
    message_id=message_id,
    chat_id=chat_id,
)
```

Some platforms or chat types may impose API restrictions. A successful method call depends on the messenger's permissions and API rules.

## Use a Reply Markup

A keyboard can be attached to a message through the `markup` or `reply_markup` argument, depending on the method and platform.

```python
await bot.send_message(
    "Choose an option:",
    chat_id=chat_id,
    markup=keyboard,
)
```

The [Keyboards](08-keyboards.md) lesson explains how to create the `keyboard` object.

## Message Formatting

Formatting options are not perfectly identical across the three messengers. For example, the client constructors for Bale and Soroush Plus accept `parse_mode`; the Rubika constructor does not expose the same option.

Use the format supported by your platform and consult its method reference for available parameters.

## Good Practices

- Keep messages clear and concise.
- Validate user-provided text before using it in application logic.
- Do not assume every update has a `chat_id` or `message_id`.
- Handle API exceptions where a failed request should not stop the rest of your application.
- Check the platform support table before relying on a less common method.

## Next Step

Continue to [Sending Media](07-sending-media.md) to send files and other media types.
