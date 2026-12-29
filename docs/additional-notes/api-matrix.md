# API Matrix

This page summarizes the current source-level differences among Bale, Rubika, and Soroush Plus.

**Legend**

- **Shared** — the name is present in all three current modules.
- **Varies** — related functionality exists, but signatures, payloads, or behavior differ.
- **Platform-only** — the named helper/filter/builder is present only in the indicated module in the inspected source.
- **Verify** — check the platform API reference before relying on it.

This matrix is a navigation aid, not a substitute for the exact method support tables.

## Client and Runtime

| Capability | Bale | Rubika | Soroush Plus |
| --- | --- | --- | --- |
| `BotClient` | Yes | Yes | Yes |
| `on_update()` | Shared | Shared | Shared |
| `on_limit()` | Shared | Shared | Shared |
| `input()` | Shared | Shared | Shared |
| `start()` / `stop()` / `close()` | Shared concept | Shared concept | Shared concept |
| `run()` | Yes | Yes | Yes |
| Async context manager | Yes | Yes | Yes |
| `parse_mode` constructor option | Yes | No | Yes |
| Offset persistence constructor options | No | Yes | No |

## Filters

| Filter family | Bale | Rubika | Soroush Plus |
| --- | --- | --- | --- |
| Text/caption | Shared | Shared | Shared |
| Chat type | Shared | Shared | Shared |
| Command/equals/regex | Shared | Shared | Shared |
| Common media | Shared | Shared | Shared |
| Callback/contact/location/forward | Shared | Shared | Shared |
| User/chat ID | Shared | Shared | Shared |
| State filter | Shared | Shared | Shared |
| Membership checks | Yes | Yes | Not in current module |
| New/left member | Yes | Yes | Not in current module |
| Pre-checkout/payment filters | Yes | Yes | No shared parity |
| Inline query/message | No | Yes | No |
| Endpoint/event filters | No | Yes | No |

## Keyboard Builders

| Builder | Bale | Rubika | Soroush Plus |
| --- | --- | --- | --- |
| `KeyboardButton` | Yes | Yes | Yes |
| `KeyboardRow` | Yes | Yes | Yes |
| `Keyboard` | Yes | Yes | Yes |
| `InLineButton` | Yes | Yes | Yes |
| `InLineRow` | Yes | Yes | Yes |
| `InLine` | Yes | Yes | Yes |
| `InputFile` | Yes | Yes | Yes |
| `BotCommand` | Yes | Yes | Yes |
| `ReplyKeyboardRemove` | Yes | Yes | Yes |
| Selection/picker builders | No | Yes | No |
| `Metadata` / `MetadataPart` | No | Yes | No |

## Message and Media Methods

| Method family | Bale | Rubika | Soroush Plus |
| --- | --- | --- | --- |
| `send_message()` | Yes | Yes | Yes |
| `reply()` | Yes | Yes | Yes |
| `send_photo()` | Yes | Yes | Yes |
| `send_audio()` | Yes | Yes | Yes |
| `send_document()` | Yes | Yes | Yes |
| `send_video()` | Yes | Yes | Yes |
| `send_animation()` | Yes | Yes | Yes |
| `send_voice()` | Yes | Yes | Yes |
| `send_video_note()` | Not in inspected client | Not in inspected client | Yes |
| `send_media_group()` | Yes | Verify | Yes |
| `send_location()` | Yes | Yes | Yes |
| `send_contact()` | Yes | Verify | Yes |
| Edit/delete methods | Yes | Yes | Yes |
| Forward/copy methods | Yes | Yes | Yes |

A method being present does not imply identical parameter names, defaults, media input types, or return objects.

## File Handling

| Capability | Bale | Rubika | Soroush Plus |
| --- | --- | --- | --- |
| `get_file()` | Yes | Yes | Yes |
| `create_download_link()` | Yes | Yes | Yes |
| `download_file()` | Yes | Different workflow | Yes |
| URL-oriented `download()` | Yes | Yes | Yes |
| Upload-specific request workflow | Standard file helpers | `request_send_file()` | Platform upload helpers |

## Webhooks

| Capability | Bale | Rubika | Soroush Plus |
| --- | --- | --- | --- |
| `set_webhook()` | Yes | Yes, maps endpoint registrations | Yes |
| `delete_webhook()` | Yes | Yes | Yes |
| `get_webhook_info()` | Yes | Verify | Yes |
| Built-in webhook runtime | Yes | Yes | Yes |
| `webhook_secret` runtime option | Yes | No matching option | Yes |
| Endpoint-specific webhook registration | No matching Rubika-style helper | Yes | No |

## Administration and Platform-Specific APIs

Bale exposes a broad set of administration and chat-management methods, including member restrictions, promotions, invite links, chat photos/descriptions, pinning, and forum topics.

Rubika exposes platform-specific endpoint, file-upload, keypad, selection, and event APIs.

Soroush Plus exposes its own Bot API-oriented operations and model wrappers.

Do not use this section as a claim that all administrative methods are shared. Consult the platform method reference.

## Shared Application Design

For code intended to run on more than one platform:

1. Keep imports in a small platform adapter module.
2. Use the common handler/filter vocabulary where available.
3. Avoid depending on nested platform model fields in business logic.
4. Wrap media and administration methods behind your own interface.
5. Check each exact method signature and support table before enabling a platform.
