## Table of Contents

- [Methods](#methods)
  - [`add_sticker_to_set`](#add_sticker_to_set)
  - [`answer_callback_query`](#answer_callback_query)
  - [`answer_pre_checkout_query`](#answer_pre_checkout_query)
  - [`ask_review`](#ask_review)
  - [`ban_chat_member`](#ban_chat_member)
  - [`ban_member`](#ban_member)
  - [`close`](#close)
  - [`close_bot`](#close_bot)
  - [`copy_message`](#copy_message)
  - [`create_chat_invite_link`](#create_chat_invite_link)
  - [`create_download_link`](#create_download_link)
  - [`create_forum_topic`](#create_forum_topic)
  - [`create_invite_link`](#create_invite_link)
  - [`create_invoice_link`](#create_invoice_link)
  - [`create_new_sticker_set`](#create_new_sticker_set)
  - [`create_referral_link`](#create_referral_link)
  - [`delete_chat_photo`](#delete_chat_photo)
  - [`delete_forum_topic`](#delete_forum_topic)
  - [`delete_message`](#delete_message)
  - [`delete_my_commands`](#delete_my_commands)
  - [`delete_webhook`](#delete_webhook)
  - [`download`](#download)
  - [`download_file`](#download_file)
  - [`edit_caption`](#edit_caption)
  - [`edit_chat_keypad`](#edit_chat_keypad)
  - [`edit_forum_topic`](#edit_forum_topic)
  - [`edit_markup`](#edit_markup)
  - [`edit_message`](#edit_message)
  - [`edit_message_caption`](#edit_message_caption)
  - [`edit_message_keypad`](#edit_message_keypad)
  - [`edit_message_media`](#edit_message_media)
  - [`edit_message_reply_markup`](#edit_message_reply_markup)
  - [`edit_message_text`](#edit_message_text)
  - [`export_chat_invite_link`](#export_chat_invite_link)
  - [`export_invite_link`](#export_invite_link)
  - [`extract_referral_payload`](#extract_referral_payload)
  - [`forward_message`](#forward_message)
  - [`get_chat`](#get_chat)
  - [`get_chat_administrators`](#get_chat_administrators)
  - [`get_chat_member`](#get_chat_member)
  - [`get_chat_member_count`](#get_chat_member_count)
  - [`get_chat_members_count`](#get_chat_members_count)
  - [`get_description`](#get_description)
  - [`get_file`](#get_file)
  - [`get_me`](#get_me)
  - [`get_my_commands`](#get_my_commands)
  - [`get_name`](#get_name)
  - [`get_profile`](#get_profile)
  - [`get_short_description`](#get_short_description)
  - [`get_updates`](#get_updates)
  - [`get_user_profile_photos`](#get_user_profile_photos)
  - [`get_webhook_info`](#get_webhook_info)
  - [`get_welcome_description`](#get_welcome_description)
  - [`input`](#input)
  - [`inquire_transaction`](#inquire_transaction)
  - [`leave_chat`](#leave_chat)
  - [`log_out`](#log_out)
  - [`on_limit`](#on_limit)
  - [`on_update`](#on_update)
  - [`pin_chat_message`](#pin_chat_message)
  - [`pin_message`](#pin_message)
  - [`promote_chat_member`](#promote_chat_member)
  - [`promote_member`](#promote_member)
  - [`remove_chat_keypad`](#remove_chat_keypad)
  - [`remove_profile`](#remove_profile)
  - [`reply`](#reply)
  - [`request_send_file`](#request_send_file)
  - [`restrict_member`](#restrict_member)
  - [`revoke_chat_invite_link`](#revoke_chat_invite_link)
  - [`revoke_invite_link`](#revoke_invite_link)
  - [`run`](#run)
  - [`send_action`](#send_action)
  - [`send_animation`](#send_animation)
  - [`send_audio`](#send_audio)
  - [`send_chat_action`](#send_chat_action)
  - [`send_contact`](#send_contact)
  - [`send_document`](#send_document)
  - [`send_file`](#send_file)
  - [`send_invoice`](#send_invoice)
  - [`send_location`](#send_location)
  - [`send_media_group`](#send_media_group)
  - [`send_message`](#send_message)
  - [`send_photo`](#send_photo)
  - [`send_poll`](#send_poll)
  - [`send_sticker`](#send_sticker)
  - [`send_video`](#send_video)
  - [`send_video_note`](#send_video_note)
  - [`send_voice`](#send_voice)
  - [`set_chat_description`](#set_chat_description)
  - [`set_chat_photo`](#set_chat_photo)
  - [`set_chat_title`](#set_chat_title)
  - [`set_description`](#set_description)
  - [`set_my_commands`](#set_my_commands)
  - [`set_name`](#set_name)
  - [`set_profile`](#set_profile)
  - [`set_settings`](#set_settings)
  - [`set_webhook`](#set_webhook)
  - [`set_welcome_description`](#set_welcome_description)
  - [`start`](#start)
  - [`stop`](#stop)
  - [`unban_chat_member`](#unban_chat_member)
  - [`unban_member`](#unban_member)
  - [`unpin_all_chat_messages`](#unpin_all_chat_messages)
  - [`unpin_all_message`](#unpin_all_message)
  - [`unpin_chat_message`](#unpin_chat_message)
  - [`unpin_message`](#unpin_message)
  - [`update_bot_endpoints`](#update_bot_endpoints)
  - [`upload_file`](#upload_file)
  - [`upload_sticker_file`](#upload_sticker_file)

# Methods

Unified reference for the public methods exposed by `BotClient` in Bale, Rubika, and Soroush. Each method is documented once; platform differences are shown in the parameter table and support matrix.

**Type convention:** The `Type` column shows one normalized type for each parameter rather than repeating platform-specific annotations. Identifier parameters are shown as `int`; adapters that accept string identifiers also continue to accept them. `Any` is used when the source does not enforce a narrower common type.

## `add_sticker_to_set`

Adds a sticker to an existing sticker set.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | Owner's user ID |
| `name` | **Required** | `str` | — | Sticker-set name |
| `sticker` | **Required** | `Union[InputSticker, dict]` | — | Sticker data as an `InputSticker` instance or a supported dictionary |

**Returns**

Bale: `dict`
Rubika: `Not annotated in source`

**Example**

```python
from bauson.bale.models import InputSticker

sticker = InputSticker(
    sticker="stickers/thanks.webp",
    format="static",
    emoji_list=["🙏"]
)

await bot.add_sticker_to_set(987654321, "sample_stickers", sticker)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `answer_callback_query`

Answers a callback query generated by an inline keyboard interaction.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `callback_id` | **Required** | `str` | — | Callback query identifier |
| `text` | **Optional** | `str` | `None` | Text to show to the user |
| `show_alert` | **Optional** | `bool` | Bale: `False`
Rubika: `False`
Soroush: `None` | Whether to display the response as an alert |
| `url` | **Optional** | `str` | `None` | URL used by this operation |
| `cache_time` | **Optional** | `int` | `None` | Value for `cache time`. |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.answer_callback_query("callback_query_id", show_alert=False)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `answer_pre_checkout_query`

Answers a payment pre-checkout query.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `pre_checkout_query_id` | **Required** | `str` | — | Pre-checkout query identifier |
| `ok` | **Required** | `bool` | — | Whether the payment can proceed |
| `error_message` | **Optional** | `str` | `None` | Error message when the query is rejected |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.answer_pre_checkout_query(
    "pre_checkout_123", ok
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `ask_review`

Requests a review from a user after a delay.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | Target user ID |
| `delay` | **Required** | `int` | — | Delay in seconds. The implementation accepts values from 0 to 10 seconds |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.ask_review(987654321, 5)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `ban_chat_member`

Performs the `ban_chat_member` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | Identifier of the target user |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.ban_chat_member(user_id=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ❌ |

## `ban_member`

Bans a member from a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | User ID to ban |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; resolved from the current update when omitted in a handler |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.ban_member(987654321, chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ❌ |

## `close`

Stops the bot's running tasks and closes its HTTP session.

No parameters.


**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.close()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `close_bot`

Performs the `close_bot` operation using the selected platform's Bot API.

No parameters.


**Returns**

Soroush: `ApiResponse`

**Example**

```python
await bot.close_bot()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ❌ |
| Soroush | ✅ |

## `copy_message`

Copies a message from one chat to another.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `from_chat_id` | **Required** | `int` | — | Chat containing the original message |
| `message_id` | **Required** | `int` | — | ID of the message to copy |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the current update |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard markup attached to the copied message |
| `message_thread_id` | **Optional** | `int` | `None` | Destination topic/thread identifier, when sending to a forum chat |
| `caption` | **Optional** | `str` | `None` | Caption text accompanying the media |
| `parse_mode` | **Optional** | `str` | `None` | Message parsing mode |
| `caption_entities` | **Optional** | `Any` | `None` | Value for `caption entities`. |

**Returns**

Bale: `MessageResponse`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.copy_message(987654321, 101, chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `create_chat_invite_link`

Creates a new invitation link for a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |
| `name` | **Optional** | `str` | `None` | Name assigned to the invitation link |
| `expire_date` | **Optional** | `int` | `None` | Unix timestamp when the invitation link expires |
| `member_limit` | **Optional** | `int` | `None` | Maximum number of users who can join through the link |
| `creates_join_request` | **Optional** | `bool` | `None` | Whether users must send a join request instead of joining immediately |

**Returns**

Bale: `Union[str, None]`
Rubika: `Not annotated in source`

**Example**

```python
await bot.create_chat_invite_link(
    chat_id=123456789,
    name="Temporary invitation",
    member_limit=10
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `create_download_link`

Creates a download link for a file path.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file_path` | **Required** | `str` | — | File path supplied to the download-link helper |

**Returns**

Bale: `str`
Rubika: `Not annotated in source`
Soroush: `str`

**Example**

```python
await bot.create_download_link("documents/report.pdf")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `create_forum_topic`

Creates a forum topic in a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `name` | **Required** | `str` | — | Name of the new topic |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.create_forum_topic("Announcements", chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `create_invite_link`

Returns the public link to the bot using its username. This method does not create a group or chat invitation link.

No parameters.


**Returns**

Bale: `Union[str, None]`
Rubika: `Not annotated in source`

**Example**

```python
await bot.create_invite_link()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `create_invoice_link`

Creates a URL for an invoice without sending a message.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `title` | **Required** | `str` | — | Invoice title |
| `description` | **Required** | `str` | — | Invoice description |
| `payload` | **Required** | `str` | — | Bot-defined invoice payload |
| `provider_token` | **Required** | `str` | — | Payment provider token |
| `prices` | **Required** | `list[LabeledPrice]` | — | Non-empty list of `LabeledPrice` objects or API-shaped price dictionaries |

**Returns**

Bale: `Union[str, None]`
Rubika: `Not annotated in source`

**Example**

```python
await bot.create_invoice_link("Sample title", "A sample description", "order_123", "PROVIDER_TOKEN", [LabeledPrice(label='Item', amount=100000)])
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `create_new_sticker_set`

Creates a new sticker set for a user.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | User ID who owns the sticker set |
| `name` | **Required** | `str` | — | Unique sticker-set name |
| `title` | **Required** | `str` | — | Display title of the sticker set |
| `sticker` | **Required** | `Union[list[Union[InputSticker, dict]], InputSticker, dict]` | — | Sticker data. An `InputSticker` instance or a supported dictionary may be used; local file sources are uploaded as multipart file data |
| `sticker_format` | **Optional** | `str` | `None` | Sticker format value accepted by the Bale API |
| `sticker_type` | **Optional** | `str` | `None` | Sticker type value accepted by the Bale API |

**Returns**

Bale: `dict`
Rubika: `Not annotated in source`

**Example**

```python
from bauson.bale.models import InputSticker

sticker = InputSticker(
    sticker="stickers/hello.webp",
    format="static",
    emoji_list=["👋"]
)

await bot.create_new_sticker_set(
    987654321,
    "sample_stickers",
    "Sample Stickers",
    sticker
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `create_referral_link`

Creates a referral link using a payload.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `payload` | **Required** | `Union[str, int]` | — | Payload to embed in the referral link |

**Returns**

Bale: `str`
Rubika: `Not annotated in source`

**Example**

```python
await bot.create_referral_link("order_123")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `delete_chat_photo`

Deletes a chat's profile photo.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.delete_chat_photo(chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `delete_forum_topic`

Deletes a forum topic.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_thread_id` | **Required** | `int` | — | Identifier of the topic to delete |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.delete_forum_topic(
    message_thread_id=42,
    chat_id=123456789
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `delete_message`

Deletes a message.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** | `int` | — | ID of the message to delete |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; may be resolved from the current update |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.delete_message(101, chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `delete_my_commands`

Deletes the bot's configured commands.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `scope` | **Optional** | `Any` | `None` | Value for `scope`. |
| `language_code` | **Optional** | `str` | `None` | Value for `language code`. |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.delete_my_commands()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `delete_webhook`

Deletes the configured webhook.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `drop_pending_updates` | **Optional** | `bool` | `None` | Value for `drop pending updates`. |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`
Soroush: `ApiResponse`

**Example**

```python
await bot.delete_webhook()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `download`

Downloads one URL or multiple URLs to local files.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `urls` | **Required** | `Any` | — | A URL string or a non-empty list/tuple of URL strings |
| `file_name` | **Optional** | `str` | `None` | Output filename for one URL. For multiple URLs, provide a list/tuple with one filename per URL; when omitted, names are derived from the URL paths |
| `count_synchronic` | **Optional** | `int` | `3` | Maximum number of downloads running at the same time |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.download("https://example.com/file.jpg")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ❌ |

## `download_file`

Downloads one or more Bale files to local destinations.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file` | **Required** | `str` | — | A file identifier or `File` object, or a list/tuple of them |
| `destination` | **Required** | `Any` | — | For one file, the destination file path. For multiple files, a destination directory or a list/tuple containing one destination path per file |
| `count_synchronic` | **Optional** | `int` | `3` | Maximum number of files downloaded at the same time |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.download_file(file=..., destination=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `edit_caption`

Edits a message caption.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** | `int` | — | ID of the message to edit |
| `caption` | **Optional** | `str` | `None` | New caption |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; may be resolved from the current update |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | New keyboard markup |

**Returns**

Bale: `EditedMessage`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.edit_caption(101, caption="A sample caption", chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `edit_chat_keypad`

Performs the `edit_chat_keypad` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |
| `chat_keypad` | **Optional** | `Any` | `None` | Custom keypad configuration for the chat |
| `chat_keypad_type` | **Optional** | `ChatKeypadTypeEnum` | `ChatKeypadTypeEnum.New` | Value for `chat keypad type`. |

**Returns**

Rubika: `Not annotated in source`

**Example**

```python
await bot.edit_chat_keypad()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ✅ |
| Soroush | ❌ |

## `edit_forum_topic`

Edits the name of an existing forum topic.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_thread_id` | **Required** | `int` | — | Identifier of the topic to edit |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |
| `name` | **Optional** | `str` | `None` | New topic name. When omitted, no name field is sent |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.edit_forum_topic(
    message_thread_id=42,
    name="Project Updates",
    chat_id=123456789
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `edit_markup`

Edits the keyboard attached to a message.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** | `int` | — | ID of the message to edit |
| `markup` | **Required** on Bale, Rubika; **Optional** on Soroush | `Union[InLine, Keyboard]` | Bale: —
Rubika: —
Soroush: `None` | New keyboard markup |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; may be resolved from the current update |

**Returns**

Bale: `EditedMessage`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.edit_markup(101, None, chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `edit_message`

Edits a text message.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** | `int` | — | ID of the message to edit |
| `text` | **Required** | `str` | — | New message text |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; may be resolved from the current update |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | New keyboard markup |

**Returns**

Bale: `EditedMessage`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.edit_message(101, "Hello!", chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `edit_message_caption`

Performs the `edit_message_caption` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** on Bale, Rubika; **Optional** on Soroush | `int` | Bale: —
Rubika: —
Soroush: `None` | Identifier of the target message |
| `caption` | **Optional** | `str` | `None` | Caption text accompanying the media |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |
| `parse_mode` | **Optional** | `str` | `None` | Message parsing mode |
| `caption_entities` | **Optional** | `Any` | `None` | Value for `caption entities`. |
| `inline_message_id` | **Optional** | `Any` | `None` | Identifier of the inline message |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.edit_message_caption(message_id=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `edit_message_keypad`

Performs the `edit_message_keypad` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** | `int` | — | Identifier of the target message |
| `inline_keypad` | **Required** | `Any` | — | Value for `inline keypad`. |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |

**Returns**

Rubika: `Not annotated in source`

**Example**

```python
await bot.edit_message_keypad(message_id=..., inline_keypad=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ✅ |
| Soroush | ❌ |

## `edit_message_media`

Performs the `edit_message_media` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Optional** | `int` | `None` | Identifier of the target message |
| `media` | **Optional** | `list` | `None` | Media payload or list of media items |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |
| `inline_message_id` | **Optional** | `Any` | `None` | Identifier of the inline message |

**Returns**

Soroush: `Not annotated in source`

**Example**

```python
await bot.edit_message_media()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ❌ |
| Soroush | ✅ |

## `edit_message_reply_markup`

Performs the `edit_message_reply_markup` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** on Bale, Rubika; **Optional** on Soroush | `int` | Bale: —
Rubika: —
Soroush: `None` | Identifier of the target message |
| `reply_markup` | **Required** on Bale, Rubika; **Optional** on Soroush | `Union[InLine, Keyboard]` | Bale: —
Rubika: —
Soroush: `None` | Keyboard or reply markup attached to the message |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |
| `inline_message_id` | **Optional** | `Any` | `None` | Identifier of the inline message |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.edit_message_reply_markup(message_id=..., reply_markup=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `edit_message_text`

Performs the `edit_message_text` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** on Bale, Rubika; **Optional** on Soroush | `int` | Bale: —
Rubika: —
Soroush: `None` | Identifier of the target message |
| `text` | **Required** on Bale, Rubika; **Optional** on Soroush | `str` | Bale: —
Rubika: —
Soroush: `None` | Text content to send or update |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |
| `parse_mode` | **Optional** | `str` | `None` | Message parsing mode |
| `entities` | **Optional** | `list` | `None` | Value for `entities`. |
| `disable_web_page_preview` | **Optional** | `bool` | `None` | Value for `disable web page preview`. |
| `inline_message_id` | **Optional** | `Any` | `None` | Identifier of the inline message |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.edit_message_text(message_id=..., text=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `export_chat_invite_link`

Exports the primary invite link for a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `Union[str, None]`
Rubika: `Not annotated in source`

**Example**

```python
await bot.export_chat_invite_link(chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `export_invite_link`

Exports the primary invite link for a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `Union[str, None]`
Rubika: `Not annotated in source`

**Example**

```python
await bot.export_invite_link(chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `extract_referral_payload`

Extracts a referral payload from text.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `text` | **Required** | `str` | — | Text that may contain a referral link or payload |

**Returns**

Bale: `Union[str, None]`
Rubika: `Not annotated in source`

**Example**

```python
await bot.extract_referral_payload("Hello!")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ❌ |

## `forward_message`

Forwards a message from one chat to another.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `from_chat_id` | **Required** | `int` | — | Chat containing the original message |
| `message_id` | **Required** | `int` | — | ID of the message to forward |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the current update |
| `message_thread_id` | **Optional** | `int` | `None` | Destination topic/thread identifier, when sending to a forum chat |
| `disable_notification` | **Optional** | `bool` | `None` | Whether to send without a notification |

**Returns**

Bale: `MessageResponse`
Rubika: `Not annotated in source`
Soroush: `MessageResponse`

**Example**

```python
await bot.forward_message(987654321, 101, chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `get_chat`

Gets information about a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; resolved from the current update when omitted in a handler |

**Returns**

Bale: `ChatFullInfo`
Rubika: `Not annotated in source`

**Example**

```python
await bot.get_chat(chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ❌ |

## `get_chat_administrators`

Gets the administrators of a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; may be resolved from the current update |

**Returns**

Bale: `ChatAdministratorsResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.get_chat_administrators(chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `get_chat_member`

Gets information about a specific chat member.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | User ID |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; may be resolved from the current update |

**Returns**

Bale: `ChatMember`
Rubika: `Not annotated in source`

**Example**

```python
await bot.get_chat_member(987654321, chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ❌ |

## `get_chat_member_count`

Gets the number of members in a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; may be resolved from the current update |

**Returns**

Bale: `Union[int, None]`
Rubika: `Not annotated in source`

**Example**

```python
await bot.get_chat_member_count(chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `get_chat_members_count`

Compatibility alias for `get_chat_member_count`. Gets the number of members in a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; may be resolved from the current update |

**Returns**

Bale: `Union[int, None]`
Rubika: `Not annotated in source`

**Example**

```python
await bot.get_chat_members_count(chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `get_description`

Gets the bot's short description.

No parameters.


**Returns**

Bale: `BotShortDescription`
Rubika: `Not annotated in source`

**Example**

```python
description = await bot.get_description()
print(description.value)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ❌ |

## `get_file`

Gets file information by its identifier.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file_id` | **Required** | `str` | — | Bale file identifier |

**Returns**

Bale: `File`
Rubika: `Not annotated in source`
Soroush: `File`

**Example**

```python
await bot.get_file("BALE_FILE_ID")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `get_me`

Gets information about the current bot, including its identity and the bot-level settings exposed by Bale.

No parameters.


**Returns**

Bale: `GetMeResponse`
Rubika: `Not annotated in source`
Soroush: `GetMeResponse`

**Example**

```python
me = await bot.get_me()
print(me.id, me.username)
print(me.can_join_groups, me.has_topics_enabled)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `get_my_commands`

Gets the bot's configured commands.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `scope` | **Optional** | `Any` | `None` | Value for `scope`. |
| `language_code` | **Optional** | `str` | `None` | Value for `language code`. |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.get_my_commands()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `get_name`

Gets the bot's current display name.

No parameters.


**Returns**

Bale: `BotName`
Rubika: `Not annotated in source`

**Example**

```python
name = await bot.get_name()
print(name.value)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ❌ |

## `get_profile`

Gets the bot information exposed by `get_me`.

No parameters.


**Returns**

Bale: `GetMeResponse`
Rubika: `Not annotated in source`

**Example**

```python
profile = await bot.get_profile()
print(profile.full_name, profile.username)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ❌ |

## `get_short_description`

Gets the same short description returned by `get_description`.

No parameters.


**Returns**

Bale: `BotShortDescription`
Rubika: `Not annotated in source`

**Example**

```python
await bot.get_short_description()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `get_updates`

Gets updates from the Bale Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `offset` | **Optional** | `int` | `None` | Identifier of the first update to return |
| `limit` | **Optional** | `int` | `None` | Maximum number of updates to retrieve |
| `timeout` | **Optional** | `int` | `None` | Long-polling timeout |
| `request_timeout` | **Optional** | `float` | `None` | HTTP request timeout for this call |
| `offset_id` | **Optional** | `int` | `None` | Value for `offset id`. |
| `allowed_updates` | **Optional** | `list` | `None` | Value for `allowed updates`. |

**Returns**

Bale: `dict[str, Any]`
Rubika: `Not annotated in source`
Soroush: `dict[str, Any]`

**Example**

```python
await bot.get_updates(offset=0, limit=20, timeout=10)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `get_user_profile_photos`

Performs the `get_user_profile_photos` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | Identifier of the target user |
| `offset` | **Optional** | `int` | `None` | Starting offset or identifier for pagination |
| `limit` | **Optional** | `int` | `None` | Maximum number of items to return |

**Returns**

Soroush: `UserProfilePhotos`

**Example**

```python
await bot.get_user_profile_photos(user_id=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ❌ |
| Soroush | ✅ |

## `get_webhook_info`

Gets information about the current webhook.

No parameters.


**Returns**

Bale: `WebhookInfo`
Rubika: `Not annotated in source`
Soroush: `WebhookInfo`

**Example**

```python
await bot.get_webhook_info()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `get_welcome_description`

Gets the bot's welcome/about description.

No parameters.


**Returns**

Bale: `BotDescription`
Rubika: `Not annotated in source`

**Example**

```python
description = await bot.get_welcome_description()
print(description.value)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ❌ |

## `input`

Sends an optional prompt and waits for a response of the requested content type from the sender of the current update.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `text` | **Required** | `str` | — | Prompt text; an empty string waits without sending a prompt |
| `chat_id` | **Optional** | `int` | `None` | Destination chat for the prompt. In group or channel handlers, provide it explicitly |
| `wait_for` | **Optional** | `Any` | `None` | Chat ID used to match the incoming response; defaults to the current update's chat ID |
| `time_out` | **Optional** | `int` | `10` | Maximum wait in seconds. Use `None` to wait indefinitely |
| `type` | **Optional** | `str` | `'text'` | Expected response type: `'text'`, `'image'`, `'document'`, or `'video'` |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
answer = await bot.input("What is your name?")
photo = await bot.input("Send an image", type="image")
document = await bot.input("Send a document", type="document")
video = await bot.input("Send a video", type="video")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `inquire_transaction`

Gets information about a transaction.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `transaction_id` | **Required** | `str` | — | Transaction identifier |

**Returns**

Bale: `dict`
Rubika: `Not annotated in source`

**Example**

```python
await bot.inquire_transaction("TXN_123456")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `leave_chat`

Leaves a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Chat ID to leave; may be resolved from the current update |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.leave_chat(chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `log_out`

Performs the `log_out` operation using the selected platform's Bot API.

No parameters.


**Returns**

Soroush: `ApiResponse`

**Example**

```python
await bot.log_out()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ❌ |
| Soroush | ✅ |

## `on_limit`

Limits how often a registered update handler can run for each user within a time window. Apply `on_limit` immediately below `on_update` in the decorator stack.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `time` | **Optional** | `float` | `60` | Length of the rate-limit window in seconds |
| `count` | **Optional** | `int` | `5` | Maximum number of allowed handler executions per user during the window |
| `delete_message` | **Optional** | `bool` | `False` | Deletes a rejected message when it has a message ID |
| `text` | **Optional** | `str` | Default warning message text (source value omitted) | Warning sent on the first rejected update in the current limit period. `{rest_time}` is replaced with the remaining wait time in seconds |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
@bot.on_update()
@bot.on_limit(time=60, count=5, delete_message=True)
async def handle_update(update):
    await bot.reply("Hello!")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `on_update`

Registers an update handler.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `*filter_func` | **Optional** | `Any` | — | Filter function or functions used to select updates |
| `*filter_funcs` | **Optional** | `Any` | — | Value for `filter funcs`. |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
@bot.on_update()
async def handle_update(update):
    await bot.reply("Hello!")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `pin_chat_message`

Performs the `pin_chat_message` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** | `int` | — | Identifier of the target message |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.pin_chat_message(message_id=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `pin_message`

Pins a message in a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** | `int` | — | Message ID to pin |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.pin_message(101, chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `promote_chat_member`

Performs the `promote_chat_member` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | Identifier of the target user |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |
| `**permissions` | **Optional** | `Any` | — | Permissions to apply |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.promote_chat_member(user_id=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `promote_member`

Promotes a member and assigns administrative permissions.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | User to promote |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |
| `can_change_info` | **Optional** | `bool` | `None` | Allows changing chat information |
| `can_post_messages` | **Optional** | `bool` | `None` | Allows posting messages where supported |
| `can_edit_messages` | **Optional** | `bool` | `None` | Allows editing messages where supported |
| `can_delete_messages` | **Optional** | `bool` | `None` | Allows deleting messages |
| `can_manage_video_chats` | **Optional** | `bool` | `None` | Allows managing video chats |
| `can_invite_users` | **Optional** | `bool` | `None` | Allows inviting users |
| `can_restrict_members` | **Optional** | `bool` | `None` | Allows restricting members |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.promote_member(
    987654321, chat_id=123456789
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `remove_chat_keypad`

Performs the `remove_chat_keypad` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |

**Returns**

Rubika: `Not annotated in source`

**Example**

```python
await bot.remove_chat_keypad()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ✅ |
| Soroush | ❌ |

## `remove_profile`

Removes the bot's current profile photo.

No parameters.


**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.remove_profile()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `reply`

Replies to the message in the current update.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `text` | **Required** | `str` | — | Non-empty reply text |
| `markup` | **Optional** | `Union[Keyboard, InLine]` | `None` | Keyboard markup to attach |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Alternative reply keyboard markup; when supplied, it takes precedence over `markup` |

**Returns**

Bale: `Union[MessageResponse, None]`
Rubika: `Not annotated in source`
Soroush: `MessageResponse`

**Example**

```python
await bot.reply("Hello!")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `request_send_file`

Performs the `request_send_file` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `type` | **Optional** | `FileTypeEnum` | `FileTypeEnum.File` | Value for `type`. |

**Returns**

Rubika: `Not annotated in source`

**Example**

```python
await bot.request_send_file()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ✅ |
| Soroush | ❌ |

## `restrict_member`

Changes a member's permissions in a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | User whose permissions will be changed |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |
| `can_send_messages` | **Optional** | `bool` | `None` | Whether the member can send text messages |
| `can_send_audios` | **Optional** | `bool` | `None` | Whether the member can send audio files |
| `can_send_documents` | **Optional** | `bool` | `None` | Whether the member can send documents |
| `can_send_photos` | **Optional** | `bool` | `None` | Whether the member can send photos |
| `can_send_videos` | **Optional** | `bool` | `None` | Whether the member can send videos |
| `can_send_video_notes` | **Optional** | `bool` | `None` | Whether the member can send video notes |
| `can_send_voice_notes` | **Optional** | `bool` | `None` | Whether the member can send voice notes |
| `can_send_polls` | **Optional** | `bool` | `None` | Whether the member can send polls |
| `can_send_other_messages` | **Optional** | `bool` | `None` | Whether the member can send other message types |
| `can_add_web_page_previews` | **Optional** | `bool` | `None` | Whether the member can add webpage previews |
| `can_change_info` | **Optional** | `bool` | `None` | Whether the member can change chat information |
| `can_invite_users` | **Optional** | `bool` | `None` | Whether the member can invite users |
| `can_pin_messages` | **Optional** | `bool` | `None` | Whether the member can pin messages |
| `use_independent_chat_permissions` | **Optional** | `bool` | `None` | Whether permissions are treated independently |
| `until_date` | **Optional** | `int` | `None` | Unix timestamp when the restriction expires |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.restrict_member(
    987654321, chat_id=123456789
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `revoke_chat_invite_link`

Performs the `revoke_chat_invite_link` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `invite_link` | **Required** | `Any` | — | Value for `invite link`. |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.revoke_chat_invite_link(invite_link=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `revoke_invite_link`

Revokes an invite link.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `invite_link` | **Required** | `str` | — | Invite link to revoke |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `Union[str, None]`
Rubika: `Not annotated in source`

**Example**

```python
await bot.revoke_invite_link("https://bale.ai/invite/example", chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `run`

Runs the bot using a synchronous entry point, or executes a standalone task when `task` is supplied.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `timeout` | **Optional** | `int` | `15` | Polling timeout |
| `sleep` | **Optional** | `float` | `0.7` | Delay between polling cycles |
| `webhook_path` | **Optional** | `str` | `'/webhook'` | Local path used by the webhook server |
| `host` | **Optional** | `str` | `'0.0.0.0'` | Host address for the webhook server |
| `port` | **Optional** | `int` | `8000` | Port for the webhook server |
| `webhook_url` | **Optional** | `str` | `None` | Public webhook URL used in webhook mode |
| `webhook_secret` | **Optional** | `str` | `None` | Secret used to validate webhook requests |
| `professional` | **Optional** | `bool` | `False` | Enables diagnostic logging and per-update performance reporting |
| `task` | **Optional** | `Any` | `None` | Callable to execute once instead of starting the polling runtime. The callable may be synchronous or asynchronous |
| `webhook_endpoint_types` | **Optional** | `Any` | `None` | Value for `webhook endpoint types`. |
| `drop_pending_updates` | **Optional** | `bool` | `False` | Value for `drop pending updates`. |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
async def notify():
    await bot.send_message("The bot is ready!", chat_id=123456789)

bot.run(task=notify)

# Regular polling:
bot.run(
    timeout=15,
    sleep=0.7,
    webhook_path="/webhook",
    host="0.0.0.0",
    port=8000
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `send_action`

Sends a chat action/status.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `action` | **Required** | `Union[str, ActionsEnum]` | — | Action value supported by the Bale API |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the active update |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
from bauson.bale.enums import ActionsEnum

await bot.send_action(ActionsEnum.TYPING, chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `send_animation`

Sends an animation.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file` | **Optional** | `str` | `None` | Animation path or Bale file identifier |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the active update |
| `caption` | **Optional** | `str` | `None` | Animation caption |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard markup |
| `is_local_file` | **Optional** | `bool` | `False` | Indicates that `file` is a local path |
| `message_thread_id` | **Optional** | `int` | `None` | Topic/thread identifier for a forum chat |
| `animation` | **Optional** | `str` | `None` | Animation file or supported media reference |
| `parse_mode` | **Optional** | `str` | `None` | Message parsing mode |
| `caption_entities` | **Optional** | `Any` | `None` | Value for `caption entities`. |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |
| `duration` | **Optional** | `int` | `None` | Duration value in seconds |
| `width` | **Optional** | `int` | `None` | Media width in pixels |
| `height` | **Optional** | `int` | `None` | Media height in pixels |
| `thumb` | **Optional** | `Any` | `None` | Value for `thumb`. |

**Returns**

Bale: `SendMediaResult`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.send_animation(
    file="animations/welcome.gif", chat_id=123456789, caption="Welcome!", is_local_file=True
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `send_audio`

Sends an audio file.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file` | **Optional** | `str` | `None` | Audio file path or Bale file identifier |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the active update |
| `caption` | **Optional** | `str` | `None` | Audio caption |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard markup |
| `is_local_file` | **Optional** | `bool` | `False` | Indicates that `file` is a local path |
| `message_thread_id` | **Optional** | `int` | `None` | Topic/thread identifier for a forum chat |
| `audio` | **Optional** | `str` | `None` | Audio file or supported media reference |
| `parse_mode` | **Optional** | `str` | `None` | Message parsing mode |
| `caption_entities` | **Optional** | `Any` | `None` | Value for `caption entities`. |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |
| `duration` | **Optional** | `int` | `None` | Duration value in seconds |
| `performer` | **Optional** | `Any` | `None` | Value for `performer`. |
| `title` | **Optional** | `str` | `None` | Title value |
| `thumb` | **Optional** | `Any` | `None` | Value for `thumb`. |

**Returns**

Bale: `SendMediaResult`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.send_audio(
    file="audio/song.mp3", chat_id=123456789, caption="A sample audio", is_local_file=True
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `send_chat_action`

Performs the `send_chat_action` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `action` | **Required** | `Any` | — | Chat action to send |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.send_chat_action(action=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `send_contact`

Sends a contact.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `phone_number` | **Required** | `str` | — | Contact phone number |
| `first_name` | **Required** | `str` | — | Contact first name |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the active update |
| `last_name` | **Optional** | `str` | `None` | Contact last name |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard markup |
| `chat_keypad` | **Optional** | `Any` | `None` | Custom keypad configuration for the chat |
| `disable_notification` | **Optional** | `bool` | `None` | Whether to send without a notification |
| `inline_keypad` | **Optional** | `Any` | `None` | Value for `inline keypad`. |
| `chat_keypad_type` | **Optional** | `ChatKeypadTypeEnum` | `None` | Value for `chat keypad type`. |
| `vcard` | **Optional** | `Any` | `None` | Value for `vcard`. |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.send_contact(
    "+989121234567", "Ali", chat_id=123456789
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `send_document`

Sends a document.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file` | **Optional** | `str` | `None` | Document path or Bale file identifier |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the active update |
| `caption` | **Optional** | `str` | `None` | Document caption |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard markup |
| `is_local_file` | **Optional** | `bool` | `False` | Indicates that `file` is a local path |
| `message_thread_id` | **Optional** | `int` | `None` | Topic/thread identifier for a forum chat |
| `document` | **Optional** | `str` | `None` | Document file or supported file reference |
| `parse_mode` | **Optional** | `str` | `None` | Message parsing mode |
| `caption_entities` | **Optional** | `Any` | `None` | Value for `caption entities`. |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |
| `thumb` | **Optional** | `Any` | `None` | Value for `thumb`. |
| `disable_content_type_detection` | **Optional** | `Any` | `None` | Value for `disable content type detection`. |

**Returns**

Bale: `SendMediaResult`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.send_document(
    file="documents/report.pdf", chat_id=123456789, caption="Monthly report", is_local_file=True
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `send_file`

Performs the `send_file` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file_id` | **Optional** | `Any` | `None` | Identifier of the file |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |
| `text` | **Optional** | `str` | `None` | Text content to send or update |
| `reply_to_message_id` | **Optional** | `int` | `None` | Identifier of the message to reply to |
| `disable_notification` | **Optional** | `bool` | `None` | Whether to send without a notification |
| `chat_keypad` | **Optional** | `Any` | `None` | Custom keypad configuration for the chat |
| `inline_keypad` | **Optional** | `Any` | `None` | Value for `inline keypad`. |
| `chat_keypad_type` | **Optional** | `ChatKeypadTypeEnum` | `None` | Value for `chat keypad type`. |
| `file` | **Optional** | `str` | `None` | Value for `file`. |
| `type` | **Optional** | `FileTypeEnum` | `FileTypeEnum.File` | Value for `type`. |

**Returns**

Rubika: `Not annotated in source`

**Example**

```python
await bot.send_file()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ❌ |
| Soroush | ❌ |

## `send_invoice`

Sends an invoice message.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `title` | **Required** | `str` | — | Invoice title |
| `description` | **Required** | `str` | — | Invoice description |
| `payload` | **Required** | `str` | — | Bot-defined invoice payload |
| `provider_token` | **Required** | `str` | — | Payment provider token |
| `prices` | **Required** | `list[LabeledPrice]` | — | Non-empty list of `LabeledPrice` items |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the active update |
| `photo_url` | **Optional** | `str` | `None` | URL of an invoice photo |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |
| `message_thread_id` | **Optional** | `int` | `None` | Topic/thread identifier for a forum chat |

**Returns**

Bale: `MessageResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.send_invoice(
    "Sample title", "A sample description", "order_123", "PROVIDER_TOKEN", [LabeledPrice(label='Item', amount=100000)],
    chat_id=123456789
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `send_location`

Sends a location.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `latitude` | **Required** | `float` | — | Latitude coordinate |
| `longitude` | **Required** | `float` | — | Longitude coordinate |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the active update |
| `horizontal_accuracy` | **Optional** | `float` | `None` | Accuracy radius of the location |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard markup |
| `chat_keypad` | **Optional** | `Any` | `None` | Custom keypad configuration for the chat |
| `disable_notification` | **Optional** | `bool` | `None` | Whether to send without a notification |
| `inline_keypad` | **Optional** | `Any` | `None` | Value for `inline keypad`. |
| `chat_keypad_type` | **Optional** | `ChatKeypadTypeEnum` | `None` | Value for `chat keypad type`. |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.send_location(
    35.6892, 51.3890, chat_id=123456789
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `send_media_group`

Sends 2 to 10 photo and/or video items as one media group. Each item can be provided as a dictionary using `Types` to identify its media type.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `media` | **Required** | `list[Union[dict, InputMediaPhoto]]` | — | Non-empty local file path, Bale file identifier, or supported remote media reference |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; resolved from the active update when omitted inside a handler |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |

**Returns**

Bale: `SendMediaGroupResult`
Rubika: `Not annotated in source`
Soroush: `SendMediaGroupResult`

**Example**

```python
from bauson.bale.enums import Types

media = [
    {
        "type": Types.photo,
        "media": "photos/one.jpg",
        "is_local_file": True,
        "caption": "First photo"
    },
    {
        "type": Types.video,
        "media": "BALE_VIDEO_FILE_ID"
    }
]

await bot.send_media_group(media=media, chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `send_message`

Sends a text message.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `text` | **Required** | `str` | — | Non-empty text of the message. Empty strings and non-string values are rejected |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID. Resolved from the active update when omitted inside a handler |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard markup to attach |
| `reply_to_message_id` | **Optional** | `int` | `None` | ID of the message to reply to |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Alternative parameter for reply keyboard markup |
| `message_thread_id` | **Optional** | `int` | `None` | Topic/thread identifier for a forum chat |
| `chat_keypad` | **Optional** | `Any` | `None` | Custom keypad configuration for the chat |
| `disable_notification` | **Optional** | `bool` | `None` | Whether to send without a notification |
| `inline_keypad` | **Optional** | `Any` | `None` | Value for `inline keypad`. |
| `chat_keypad_type` | **Optional** | `ChatKeypadTypeEnum` | `None` | Value for `chat keypad type`. |
| `metadata` | **Optional** | `Any` | `None` | Value for `metadata`. |
| `entities` | **Optional** | `list` | `None` | Value for `entities`. |
| `disable_web_page_preview` | **Optional** | `bool` | `None` | Value for `disable web page preview`. |
| `allow_sending_without_reply` | **Optional** | `bool` | `None` | Value for `allow sending without reply`. |

**Returns**

Bale: `MessageResponse`
Rubika: `Not annotated in source`
Soroush: `MessageResponse`

**Example**

```python
await bot.send_message("Hello!", chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `send_photo`

Sends a photo.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file` | **Optional** | `str` | `None` | Photo file path, file identifier, or supported file value |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; resolved from the current update when omitted in a handler |
| `from_chat_id` | **Optional** | `int` | `None` | Source chat ID when using a photo from another chat |
| `caption` | **Optional** | `str` | `None` | Caption displayed with the photo |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard markup |
| `is_local_file` | **Optional** | `bool` | `False` | Set to `True` when `file` is a local filesystem path |
| `message_thread_id` | **Optional** | `int` | `None` | Topic/thread identifier for a forum chat |
| `photo` | **Optional** | `str` | `None` | Photo file, file identifier, or supported media reference |
| `parse_mode` | **Optional** | `str` | `None` | Message parsing mode |
| `caption_entities` | **Optional** | `Any` | `None` | Value for `caption entities`. |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |

**Returns**

Bale: `SendMediaResult`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.send_photo(
    file="photos/sunset.jpg",
    chat_id=123456789,
    caption="A beautiful sunset",
    is_local_file=True
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `send_poll`

Performs the `send_poll` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `question` | **Required** | `Any` | — | Poll question text |
| `options` | **Required** | `list` | — | Poll answer options |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |

**Returns**

Rubika: `Not annotated in source`

**Example**

```python
await bot.send_poll(question=..., options=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ✅ |
| Soroush | ❌ |

## `send_sticker`

Sends a sticker to a chat. Bale sticker file identifiers and local sticker files are supported, including animated stickers in TGS format where accepted by Bale.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `sticker` | **Optional** | `str` | `None` | Alternative name for the sticker source; used when `file` is omitted |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the active update |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |
| `message_thread_id` | **Optional** | `int` | `None` | Topic/thread identifier for a forum chat |
| `emoji` | **Optional** | `str` | `None` | Emoji associated with the sticker, if supported by the API |
| `is_local_file` | **Optional** | `bool` | `False` | Set to `True` when `file` is a local filesystem path |
| `file` | **Optional** | `str` | `None` | Sticker file path or Bale file identifier |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Value for `markup`. |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |

**Returns**

Bale: `SendMediaResult`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.send_sticker(
    file="stickers/hello.tgs",
    chat_id=123456789,
    is_local_file=True
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `send_video`

Sends a video.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file` | **Optional** | `str` | `None` | Video path or Bale file identifier |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the active update |
| `caption` | **Optional** | `str` | `None` | Video caption |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard markup |
| `is_local_file` | **Optional** | `bool` | `False` | Indicates that `file` is a local path |
| `message_thread_id` | **Optional** | `int` | `None` | Topic/thread identifier for a forum chat |
| `video` | **Optional** | `str` | `None` | Video file or supported media reference |
| `parse_mode` | **Optional** | `str` | `None` | Message parsing mode |
| `caption_entities` | **Optional** | `Any` | `None` | Value for `caption entities`. |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |
| `duration` | **Optional** | `int` | `None` | Duration value in seconds |
| `width` | **Optional** | `int` | `None` | Media width in pixels |
| `height` | **Optional** | `int` | `None` | Media height in pixels |
| `thumb` | **Optional** | `Any` | `None` | Value for `thumb`. |
| `supports_streaming` | **Optional** | `Any` | `None` | Value for `supports streaming`. |

**Returns**

Bale: `SendMediaResult`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.send_video(
    file="videos/demo.mp4", chat_id=123456789, caption="Demo video", is_local_file=True
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `send_video_note`

Performs the `send_video_note` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file` | **Optional** | `str` | `None` | Value for `file`. |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |
| `duration` | **Optional** | `int` | `None` | Duration value in seconds |
| `length` | **Optional** | `int` | `None` | Value for `length`. |
| `is_local_file` | **Optional** | `bool` | `False` | Value for `is local file`. |
| `video_note` | **Optional** | `Any` | `None` | Value for `video note`. |
| `thumb` | **Optional** | `Any` | `None` | Value for `thumb`. |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |

**Returns**

Soroush: `Not annotated in source`

**Example**

```python
await bot.send_video_note()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ❌ |
| Soroush | ✅ |

## `send_voice`

Sends a voice message.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file` | **Optional** | `str` | `None` | Voice file path or Bale file identifier |
| `chat_id` | **Optional** | `int` | `None` | Destination chat ID; may be resolved from the active update |
| `caption` | **Optional** | `str` | `None` | Voice message caption, if supported by the API |
| `reply_to_message_id` | **Optional** | `int` | `None` | Message ID to reply to |
| `markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard markup |
| `is_local_file` | **Optional** | `bool` | `False` | Indicates that `file` is a local path |
| `message_thread_id` | **Optional** | `int` | `None` | Topic/thread identifier for a forum chat |
| `voice` | **Optional** | `str` | `None` | Voice file or supported media reference |
| `parse_mode` | **Optional** | `str` | `None` | Message parsing mode |
| `caption_entities` | **Optional** | `Any` | `None` | Value for `caption entities`. |
| `reply_markup` | **Optional** | `Union[InLine, Keyboard]` | `None` | Keyboard or reply markup attached to the message |
| `duration` | **Optional** | `int` | `None` | Duration value in seconds |

**Returns**

Bale: `SendMediaResult`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.send_voice(
    file="audio/voice.ogg", chat_id=123456789, caption="Voice message", is_local_file=True
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ✅ |

## `set_chat_description`

Sets a chat description.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `description` | **Required** | `str` | — | New chat description |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.set_chat_description("A sample description", chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `set_chat_photo`

Changes a chat's profile photo.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file` | **Optional** | `str` | `None` | Photo path, URL, or supported Bale file value |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |
| `is_local_file` | **Optional** | `bool` | `False` | Set to `True` when `file` is a local filesystem path |
| `photo` | **Optional** | `str` | `None` | Alternative name for `file`; pass either `photo` or `file`, not both |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.set_chat_photo("photos/group.jpg", chat_id=123456789, is_local_file=True)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `set_chat_title`

Changes a chat title.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `title` | **Required** | `str` | — | New chat title |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.set_chat_title("Sample title", chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `set_description`

Sets the bot's short description.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `short_description` | **Optional** | `str` | `''` | New short description, up to 255 characters. An empty string clears the text |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.set_description("A helpful assistant for your group.")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `set_my_commands`

Sets the bot's command list.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `commands` | **Required** | `list` | — | List of command definitions accepted by the API |
| `scope` | **Optional** | `Any` | `None` | Value for `scope`. |
| `language_code` | **Optional** | `str` | `None` | Value for `language code`. |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.set_my_commands([{"command": "start", "description": "Start the bot"}])
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `set_name`

Changes the bot's display name.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `name` | **Required** | `str` | — | New display name; must contain between 1 and 64 characters |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.set_name("My Bale Bot")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `set_profile`

Sets the bot's profile photo using a local image file.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `photo` | **Optional** | `str` | `None` | Path to the local image file to use as the profile photo |
| `is_local_file` | **Optional** | `bool` | `True` | Accepted for call compatibility; this implementation reads the photo from a local path |
| `file` | **Optional** | `str` | `None` | Alternative name for the local photo path when `photo` is omitted |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.set_profile(photo="images/bot-avatar.jpg")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `set_settings`

Updates one or more bot-level settings.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `can_join_groups` | **Optional** | `bool` | `None` | Whether the bot is allowed to be added to groups |
| `has_topics_enabled` | **Optional** | `bool` | `None` | Whether forum-topic functionality is enabled for the bot |
| `allows_users_to_create_topics` | **Optional** | `bool` | `None` | Whether users are allowed to create topics where the setting applies |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.set_settings(
    can_join_groups=True,
    has_topics_enabled=True
)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `set_webhook`

Sets the webhook URL.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `url` | **Required** | `str` | — | Absolute HTTPS URL that receives updates. Non-HTTPS or relative URLs are rejected before the API request |
| `certificate` | **Optional** | `str` | `None` | Value for `certificate`. |
| `ip_address` | **Optional** | `str` | `None` | Value for `ip address`. |
| `max_connections` | **Optional** | `int` | `None` | Value for `max connections`. |
| `allowed_updates` | **Optional** | `list` | `None` | Value for `allowed updates`. |
| `drop_pending_updates` | **Optional** | `bool` | `None` | Value for `drop pending updates`. |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.set_webhook("https://example.com/file.jpg")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `set_welcome_description`

Sets the bot's welcome/about description shown in the bot profile context.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `description` | **Optional** | `str` | `''` | New description, up to 512 characters. An empty string clears the text |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.set_welcome_description("Welcome! I can help you manage your tasks.")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `start`

Starts the bot asynchronously.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `polling` | **Optional** | `bool` | `True` | Uses polling when `True`; when `False`, starts in webhook mode |
| `**kwargs` | **Optional** | `Any` | — | Value for `kwargs`. |
| `drop_pending_updates` | **Optional** | `bool` | `False` | Value for `drop pending updates`. |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.start(polling=True, **kwargs)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `stop`

Requests the bot to stop.

No parameters.


**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`
Soroush: `Not annotated in source`

**Example**

```python
await bot.stop()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ✅ |
| Soroush | ✅ |

## `unban_chat_member`

Performs the `unban_chat_member` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | Identifier of the target user |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |
| `only_if_banned` | **Optional** | `bool` | `False` | Value for `only if banned`. |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.unban_chat_member(user_id=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `unban_member`

Unbans a member.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | User ID to unban |
| `chat_id` | **Optional** | `int` | `None` | Chat ID; may be resolved from the current update |
| `only_if_banned` | **Optional** | `bool` | `False` | Performs the operation only if the user is currently banned |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.unban_member(987654321, chat_id=123456789, only_if_banned=False)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `unpin_all_chat_messages`

Performs the `unpin_all_chat_messages` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.unpin_all_chat_messages()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `unpin_all_message`

Unpins all pinned messages in a chat.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.unpin_all_message(chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `unpin_chat_message`

Performs the `unpin_chat_message` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Optional** | `int` | `None` | Identifier of the target message |
| `chat_id` | **Optional** | `int` | `None` | Identifier of the target chat |

**Returns**

Bale: `Not annotated in source`
Rubika: `Not annotated in source`

**Example**

```python
await bot.unpin_chat_message()
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `unpin_message`

Unpins a message.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `message_id` | **Required** | `int` | — | Message ID to unpin |
| `chat_id` | **Optional** | `int` | `None` | Target chat ID; may be resolved from the current update |

**Returns**

Bale: `ApiResponse`
Rubika: `Not annotated in source`

**Example**

```python
await bot.unpin_message(101, chat_id=123456789)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |

## `update_bot_endpoints`

Performs the `update_bot_endpoints` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `url` | **Required** | `str` | — | URL used by this operation |
| `type` | **Optional** | `UpdateEndpointTypeEnum` | `UpdateEndpointTypeEnum.ReceiveUpdate` | Value for `type`. |

**Returns**

Rubika: `Not annotated in source`

**Example**

```python
await bot.update_bot_endpoints(url=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ✅ |
| Soroush | ❌ |

## `upload_file`

Performs the `upload_file` operation using the selected platform's Bot API.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `file` | **Required** | `str` | — | Value for `file`. |
| `type` | **Optional** | `FileTypeEnum` | `FileTypeEnum.File` | Value for `type`. |

**Returns**

Rubika: `Not annotated in source`

**Example**

```python
await bot.upload_file(file=...)
```

**Support**

| app name | support |
| - | :-: |
| Bale | ❌ |
| Rubika | ✅ |
| Soroush | ❌ |

## `upload_sticker_file`

Uploads a sticker file.

| Parameter name | Required/Optional | Type | Default | Description |
| - | - | - | - | - |
| `user_id` | **Required** | `int` | — | User ID associated with the upload |
| `sticker` | **Required** | `str` | — | Sticker file/data to upload |

**Returns**

Bale: `dict`
Rubika: `Not annotated in source`

**Example**

```python
await bot.upload_sticker_file(987654321, "stickers/hello.webp")
```

**Support**

| app name | support |
| - | :-: |
| Bale | ✅ |
| Rubika | ❌ |
| Soroush | ❌ |
