# Methods

This document groups method families that appear across Bauson's platform clients. It is a conceptual map, not a replacement for exact method signatures.

## Calling Convention

Most API methods are asynchronous:

```python
result = await bot.send_message("Hello", chat_id=chat_id)
```

A destination argument such as `chat_id` can often be omitted inside a handler because the current update context is available. Outside a handler, provide the destination explicitly.

## Common Method Families

| Family | Typical methods | Notes |
| --- | --- | --- |
| Updates | `get_updates()` | Fetch updates from the platform API |
| Identity | `get_me()` | Retrieve bot identity |
| Messages | `send_message()`, `reply()` | Text messaging |
| Media | `send_photo()`, `send_video()`, `send_audio()`, `send_document()` | File and media operations; arguments differ |
| Message lifecycle | `edit_message()`, `edit_caption()`, `edit_markup()`, `delete_message()` | Exact edit method availability differs |
| Forwarding | `forward_message()`, `copy_message()` | Platform-specific argument support |
| Files | `get_file()`, `create_download_link()`, `download_file()` | File metadata and URL formats differ |
| Callback queries | `answer_callback_query()` | Callback payload and options vary |
| Commands | `set_my_commands()`, `get_my_commands()`, `delete_my_commands()` | Command scope support varies |
| Webhooks | `set_webhook()`, `delete_webhook()`, `get_webhook_info()` | Registration models differ |
| Runtime | `start()`, `stop()`, `close()`, `run()` | Shared lifecycle concepts, not identical signatures |

## Message Methods

### `send_message()`

Send a text message to an explicit chat or the current handler chat.

```python
await bot.send_message("Hello", chat_id=chat_id)
```

The Soroush Plus client validates message text length in its implementation. Formatting, entities, previews, and reply options differ across platforms.

### `reply()`

Reply to the message associated with the current handler context:

```python
await bot.reply("Thanks for your message")
```

Do not rely on implicit context outside a handler.

### Editing and deletion

The platform clients expose editing and deletion helpers, but exact method names and parameter shapes vary. Bale and Rubika include compatibility aliases in parts of their APIs; Soroush Plus exposes both Bot API-style edit methods and compatibility helpers.

Check the platform reference before selecting an edit method.

## Media Methods

Common method names include `send_photo`, `send_audio`, `send_document`, `send_video`, `send_animation`, `send_voice`, `send_sticker`, and `send_media_group`.

Not every media method is present in every platform client. For example, the current Soroush Plus client includes `send_video_note()`, while the listed Bale and Rubika client surfaces differ.

## Administration and Chat Methods

Bale exposes a broad set of chat and membership methods, including administrator/member inspection, permissions, bans, pins, invite links, and forum topics.

Rubika and Soroush Plus expose their own subsets and naming conventions. Never assume a Bale administration method exists elsewhere just because it is a familiar Bot API operation.

## File Methods

The clients include file lookup and download helpers, but the workflows are not identical:

- Bale and Soroush Plus expose `download_file()` for platform file objects/IDs and destination paths.
- Rubika has its own `get_file()`, upload request, and file download URL workflow.
- `download()` is a URL-oriented helper in the clients that expose it.

See [Downloads](downloads.md).

## Return Values

Methods may return platform model wrappers such as `MessageResponse`, `ApiResponse`, `File`, `FileInfo`, or other response classes. Do not assume every send method returns the same model.

Inspect the method reference and the platform model module when you need a particular field.

## Compatibility Helpers

Some clients expose both Bot API-like names and compatibility aliases. Aliases are useful when porting code, but they can obscure differences in argument names or defaults.

Prefer the canonical method documented for the target platform.

## Method Review Checklist

Before using a method in shared application code:

1. Confirm it exists in each target namespace.
2. Compare parameter names and defaults.
3. Compare expected file-source formats.
4. Compare return models.
5. Check permissions and platform API restrictions.
6. Add a platform-specific adapter if the behavior is materially different.
