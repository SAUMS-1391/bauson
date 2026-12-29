# Filters

Filters are callable predicates that decide whether a handler should receive an update.

Import the platform filter namespace:

```python
from bauson.bale import filters
```

The corresponding namespaces are `bauson.rubika.filters` and `bauson.soroush.filters`.

## Shared Filter Vocabulary

The following filter names are present in all three current platform modules:

| Filter | Purpose |
| --- | --- |
| `text(pattern=None)` | Text exists; optionally match a pattern |
| `caption(pattern=None)` | Caption exists; optionally match a pattern |
| `private()` | Private chat |
| `group()` | Group chat |
| `channel()` | Channel chat |
| `is_referral()` | Referral-related update |
| `at_state(manager, state=None)` | Stored state matches |
| `callback_query(button_data=None)` | Callback query, optionally matching data |
| `contact(phone_number=None)` | Contact update, optionally matching a phone number |
| `location()` | Location update |
| `forward()` | Forwarded message |
| `document()` | Document update |
| `audio()` | Audio update |
| `regex(pattern)` | Text matches a regular expression |
| `photo()` | Photo update |
| `reply()` | Reply-related message |
| `voice()` | Voice update |
| `animation()` | Animation update |
| `video()` | Video update |
| `sticker()` | Sticker update |
| `entity()` | Message entity is present |
| `equals(text)` | Text equals a value |
| `user_id(id)` | Sender ID matches |
| `chat_id(id)` | Chat ID matches |
| `command(command=None)` | Command update; optionally a specific command |

The meaning of a filter is constrained by the fields the selected platform's update model provides.

## Platform-Only Filters

### Bale

The Bale module additionally defines:

- `new_member()`
- `left_member()`
- `is_joined(*chat_ids)`
- `not_is_joined(*chat_ids)`
- `pre_checkout_query()`
- `successful_payment()`
- `invoice()`
- `is_admin()`
- `is_member()`
- `is_creator()`
- `is_restricted()`

### Rubika

The Rubika module includes the shared vocabulary plus additional filters such as:

- `is_joined(*chat_ids)` and `not_is_joined(*chat_ids)`
- Membership checks: `is_member()`, `is_admin()`, `is_creator()`, `is_restricted()`
- `inline_query()`, `inline_message()`, `file()`
- `endpoint(endpoint_type)`
- Event filters: `event()`, `new_message()`, `edited_message()`, `removed_message()`, `started()`, `stopped()`, `updated_payment()`, `bot_joined()`, `bot_removed()`, and `bot_permissions_changed()`

### Soroush Plus

The current Soroush Plus filter module exposes the shared filter vocabulary listed above. Do not import platform-only filter names from it unless they appear in the current source/reference.

## Composition

Filter objects support boolean composition.

### AND

```python
private_text = filters.private() & filters.text()
```

### OR

```python
media = filters.photo() | filters.video()
```

### NOT

```python
not_command = ~filters.command()
```

Use a combined filter in a handler:

```python
@bot.on_update(private_text)
async def handle(update):
    await bot.reply("Private text")
```

## Multiple Decorator Arguments

Passing multiple filters to `on_update()` also means AND:

```python
@bot.on_update(filters.private(), filters.text())
async def handle(update):
    ...
```

Do not confuse this with OR. Use `|` for OR.

## Regular Expressions

The `text()` and `caption()` factories accept optional patterns, and `regex(pattern)` is available for matching text.

```python
@bot.on_update(filters.text(r"^/order\s+\d+$"))
async def order(update):
    ...
```

A regular expression should be narrow enough to avoid matching unintended messages.

## State Filter

`at_state(manager, state)` checks the state stored by a `StateManager`.

```python
@bot.on_update(filters.at_state(states, "waiting_for_name"), filters.text())
async def receive_name(update):
    ...
```

State checks require the update to contain a user ID and use the same chat/user key as the manager.

## Filter Design Guidelines

- Keep filters simple and deterministic.
- Avoid network requests inside filters.
- Combine small filters instead of writing one large custom predicate.
- Register specific handlers before broad handlers.
- Verify platform-only filters before changing imports.
- Treat callback data and user-provided text as untrusted input.
