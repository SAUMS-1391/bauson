# `bauson` vs. `Balethon`: A Feature-by-Feature Comparison

This document is a technical, side-by-side comparison of the `bauson` and `Balethon` Python libraries for building bots on the Bale messenger. It is designed to help developers choose the right tool for their specific use case, not to declare a single "winner."

> **Note on Data:** The `bauson` column is based on a direct analysis of its source code and official documentation. The `Balethon` column is based on its public GitHub repository, official website (`balethon.ir`), and available documentation. Where a feature could not be confirmed, it is marked as `Unknown` or `Not Documented`.

---

## 1. Core Architecture & Design Philosophy

| Feature | `bauson` | `Balethon` |
| :--- | :--- | :--- |
| **Primary Design Goal** | Speed, simplicity, and better bot management; abstracting repetitive API details. | Easy, concise, and high-level programming interface. |
| **Core Class** | `BotClient` — a single, unified client for all operations. | `Client` — the main entry point, often used with separate `conditions` and `objects` modules. |
| **Handler Registration** | `@bot.on_update()` — a single decorator for all update types. | `@bot.on_message()`, `@bot.on_callback_query()`, etc. — more granular, event-specific decorators. |
| **Filter Mechanism** | Filters are chained with `&`, `\|`, `~` operators on `Filter` objects (e.g., `filters.text(...) & filters.private()`). | Conditions (e.g., `private`, `text`) are passed as arguments to handler decorators (e.g., `@bot.on_message(private)`). |
| **Sync/Async Support** | Async-first, but supports both sync and async handlers. | Optimized for Asynchronous programming. |
| **Deprecation / Forward Compatibility** | Uses `_DynamicModel.__getattr__` to access unknown fields, preventing crashes on API updates. | Claims to be "unable to get deprecated and ready for unexpected responses". |

---

## 2. Update Handling & Processing

| Feature | `bauson` | `Balethon` |
| :--- | :--- | :--- |
| **Update Object** | A single `Update` class that encapsulates all possible update types (message, callback_query, etc.). | Update objects are likely segmented by type (e.g., `Message` object for message updates). |
| **Webhook Support** | `set_webhook`, `delete_webhook`, `get_webhook_info` methods are available in `BotClient`. | `set_webhook` is documented and available (`bot.set_webhook("https://...")`). |
| **Polling Support** | ✅ `get_updates` method exists. | ✅ Implicit through `bot.run()`. |
| **Update Queueing** | ✅ Advanced: Global queue (`global_queue`) and per-user queues (`user_queue_maxsize`) to prevent one user from blocking others. | Unknown / Not Documented. |
| **Contextual `chat_id`** | ✅ Uses `ContextVar` (`_current_message`) to automatically resolve `chat_id` inside handlers. | Likely relies on the `message` object passed to the handler. |

---

## 3. State Management & Conversation Flow

| Feature | `bauson` | `Balethon` |
| :--- | :--- | :--- |
| **Built-in State Manager** | ✅ `StateManager` class with `set_state_for`, `get_state_for`, `clear_state_for` methods. | ✅ `StateMachine` class (and `StateGroup`) for managing user states. |
| **State Persistence** | In-memory (dictionary) with `monotonic()` expiry; designed for ephemeral state. | Persists states to SQLite by default (`database` parameter). |
| **Auto-Expiry (TTL)** | ✅ Built-in: states expire after `expire` seconds (default 300) with an event-based cleanup loop. | Not explicitly documented, but may be achievable via database cleanup. |
| **Conversational `input()`** | ✅ Advanced: `bot.input(text, wait_for=..., time_out=10, type='image')` — waits for a specific response type (text, image, etc.) using an internal Future. | Not documented as a built-in high-level method. |

---

## 4. Rate Limiting & Performance

| Feature | `bauson` | `Balethon` |
| :--- | :--- | :--- |
| **Global API Rate Limiter** | ✅ Built-in token bucket `Limiter` class (`limit=20`, `limit_rate=20` by default). | Unknown / Not Documented. Bale API itself has limits (e.g., 10 msg/min per chat, 60 msg/min per bot). |
| **Per-User Rate Limiting** | ✅ Advanced: `@bot.on_limit(time=60, count=5)` decorator with customizable warning message and optional message deletion. | Not documented as a built-in feature. |
| **Retry on 429 (Rate Limit)** | ✅ Automatic retry with backoff, respecting the `retry_after` parameter from the API. | Unknown / Not Documented. |
| **Retry on Network Errors** | ✅ Automatic retry on `ConnectError` / `ConnectTimeout` with exponential backoff (up to 4 attempts). | Unknown / Not Documented. |

---

## 5. Messaging & Media

| Feature | `bauson` | `Balethon` |
| :--- | :--- | :--- |
| **Send Text Message** | ✅ `send_message()` | ✅ `message.reply()` or `client.send_message()` |
| **Send Photo/Audio/Video/Document** | ✅ `send_photo`, `send_audio`, `send_video`, `send_document` (supports local files and file IDs). | Likely supported via high-level methods, but details vary. |
| **Send Media Group** | ✅ `send_media_group()` — supports 2–10 items, including local files and captions. | Unknown / Not Documented. |
| **Edit Messages** | ✅ `edit_message()`, `edit_caption()`, `edit_markup()` | Likely supported (e.g., `message.edit()`). |
| **Delete Messages** | ✅ `delete_message()` | Likely supported. |
| **Forward/Copy Messages** | ✅ `forward_message()`, `copy_message()` | Likely supported. |
| **Send Location/Contact** | ✅ `send_location()`, `send_contact()` | Likely supported. |
| **Chat Actions (typing, etc.)** | ✅ `send_action()` with `ActionsEnum` | Likely supported. |

---

## 6. Keyboards & UI Components

| Feature | `bauson` | `Balethon` |
| :--- | :--- | :--- |
| **Inline Keyboards** | ✅ `InLine`, `InLineRow`, `InLineButton` classes. Supports `callback_data`, `url`, `copy_text`, `web_app`, `style`, `disabled`. | ✅ Supported (e.g., `InlineKeyboard` object). |
| **Reply Keyboards** | ✅ `Keyboard`, `KeyboardRow`, `KeyboardButton` classes. Supports `request_contact`, `request_location`, `web_app`. | ✅ Supported (e.g., `ReplyKeyboard` object). |
| **Remove Keyboard** | ✅ `ReplyKeyboardRemove` class | Likely supported. |
| **Button Styling** | ✅ `InLineButton.Red`, `Green`, `Blue` class variables for color styles. | Unknown / Not Documented. |

---

## 7. Payments & Monetization

| Feature | `bauson` | `Balethon` |
| :--- | :--- | :--- |
| **Send Invoice** | ✅ `send_invoice()` with `LabeledPrice` support. | ✅ `client.send_invoice()` documented with `LabeledPrice`. |
| **Create Invoice Link** | ✅ `create_invoice_link()` | Likely supported. |
| **Answer Pre-Checkout** | ✅ `answer_pre_checkout_query()` | ✅ Documented (`answer_pre_checkout_query`). |
| **Inquire Transaction** | ✅ `inquire_transaction()` | Unknown / Not Documented. |
| **Referral Links** | ✅ `create_referral_link()` and `extract_referral_payload()` | Likely achievable via DeepLink, but not a dedicated method. |

---

## 8. File Handling & Security

| Feature | `bauson` | `Balethon` |
| :--- | :--- | :--- |
| **Upload Local Files** | ✅ Uses `asyncio.to_thread` and multipart form data for non-blocking uploads. | Likely supported, but implementation details are unknown. |
| **Download Files (from URL)** | ✅ `download()` method with concurrency control (`count_synchronic`), progress bar, and SSRF protection (checks for public IPs). | May have a downloader example (`downloader_bot.py`), but built-in security features are undocumented. |
| **Token Redaction in Errors** | ✅ `redact_secrets()` function removes bot tokens from all error messages and tracebacks. | Not documented as a built-in security feature. |
| **Error Formatting** | ✅ `format_error()` utility for clean, contextual error logs. | Standard Python exceptions. |

---

## 9. Community, Documentation & Ecosystem

| Feature | `bauson` | `Balethon` |
| :--- | :--- | :--- |
| **Official Documentation** | ✅ Read the Docs (`bauson.readthedocs.io`). | ✅ Dedicated website (`balethon.ir`). |
| **Official Bale Tutorial** | ❌ Not listed. | ✅ **Yes** — listed as a tutorial in Bale's official docs (`docs.bale.ai`). |
| **GitHub Repository** | `SAUMS-1391/bauson`. | `Balethon/Balethon`. |
| **GitHub Stars** | Low (exact count not prominently displayed). | ~100 stars. |
| **PyPI Downloads (Monthly)** | Low (exact count not available). | ~2,770 downloads/month. |
| **Community Channels** | Bale Group, GitHub Discussions, Email. | Bale News Channel, Bale Community Chat Group. |
| **Real-World Example** | `bale-group-manager` — a group management bot built with `bauson`. | `gpt_bale_bot` — a GPT-powered bot built with `Balethon`. |
| **License** | Not explicitly stated in the README. | Not explicitly stated in the README. |

---

## 10. Migration & Interoperability

| Feature | `bauson` | `Balethon` |
| :--- | :--- | :--- |
| **Method Name Compatibility** | High — core methods (`send_message`, `edit_message`, `delete_message`, `answer_callback_query`) mirror common naming conventions. | Standard for its own API. |
| **Migration Path from `Balethon`** | Likely straightforward for basic bots. `bauson`'s `BotClient` replaces `Client`; `on_update` replaces `on_message`. | N/A (it is the source). |
| **Multi-Messenger Support** | ❌ Bale only. | ❌ Bale only. |

---

## Scoring & Conclusion

Scores are on a 1–5 scale per category (5 = strongest). The average is a simple arithmetic mean across the ten categories.

| Category | `bauson` | `Balethon` |
| :--- | :---: | :---: |
| 1. Core Architecture & Design Philosophy | 5 | 4 |
| 2. Update Handling & Processing | 5 | 3 |
| 3. State Management & Conversation Flow | 4 | 4 |
| 4. Rate Limiting & Performance | 5 | 2 |
| 5. Messaging & Media | 4 | 4 |
| 6. Keyboards & UI Components | 4 | 4 |
| 7. Payments & Monetization | 4 | 4 |
| 8. File Handling & Security | 5 | 2 |
| 9. Community, Documentation & Ecosystem | 2 | 5 |
| 10. Migration & Interoperability | 4 | 3 |
| **Average** | **4.2** | **3.5** |

**Conclusion:** `bauson` scores higher on technical architecture, rate limiting, per-user isolation, security, and forward compatibility. `Balethon` scores higher on community reach, official tutorials, and ecosystem adoption. For production bots with high user volume, rate-limit concerns, conversational flows, or security requirements, `bauson` is the stronger choice. For quick-start tutorials, official Bale documentation references, and maximum community familiarity, `Balethon` is the stronger choice. The average score favors `bauson` (4.2 vs. 3.5).
