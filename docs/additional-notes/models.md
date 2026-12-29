# Models

Each platform namespace contains model wrappers for the data returned by its messenger API.

The model modules are related, but they are not one identical schema. Use common convenience properties where available and inspect the platform model for nested fields.

## Update

`Update` is the object passed to handlers.

Common convenience properties include:

| Property | Meaning |
| --- | --- |
| `user_id` | Sender/user identifier when available |
| `chat_id` | Chat identifier when available |
| `chat_type` | Chat type when available |
| `message_id` | Message identifier when available |
| `text` | Message text when available |
| `caption` | Media caption when available |
| `author` | Sender model |
| `chat` | Chat model |
| `callback_query` | Callback query when present |

Some platform models expose additional top-level properties or aliases. A callback query may have a sender but no ordinary message text.

## Message

A message model commonly contains:

- `message_id`
- `date`
- `chat`
- `author` / `from_user`
- `text`
- `entities`
- media fields such as `photo`, `video`, `audio`, `document`, `voice`, `animation`, and `sticker`
- `caption` and `caption_entities`
- reply and forward metadata
- `reply_markup`

Not every property is populated on every message.

## User

A user model may expose identifiers, names, usernames, language information, and platform capability fields.

Avoid assuming that every user has a username or a complete name.

## Chat

A chat model may expose `id`, `type`, title, username, names, permissions, photo, location, and pinned-message information depending on the platform.

## CallbackQuery

Callback query models typically expose an identifier, sender, associated message or inline-message ID, and callback `data`.

Validate callback data before using it as an authorization or routing decision.

## File and Media Models

File model shapes vary:

- Bale exposes richer Bot API-style models such as `File`.
- Rubika has wrappers such as `UploadResult` and `FileInfo`.
- Soroush Plus exposes `File` and response wrappers with convenience aliases such as `id`, `unique_id`, `size`, and `path`.

Do not transfer a file identifier between messenger platforms.

## Serialization

Many model objects expose `to_dict()`. Use it when you need a plain representation for logging or application processing.

```python
payload = update.to_dict()
```

Serialization may preserve platform-specific fields. It is not necessarily a normalized cross-platform schema.

## Defensive Access

Use checks for optional data:

```python
if update.text is not None:
    process_text(update.text)

if update.chat_id is not None:
    await bot.send_message("Processed", chat_id=update.chat_id)
```

Do not assume an update always has a message, sender, chat, or media object.

## Raw Fields and Platform Data

Some wrappers retain the original API payload and provide dictionary-style access or a `get()` method. The exact behavior is platform-specific.

When a field is not exposed as a convenience property, inspect the relevant model implementation and API reference rather than guessing its name.

## Model Design Guidance

For cross-platform business logic, convert incoming platform objects into your own small application-level data structures. Keep platform-specific parsing at the boundary of your application.
