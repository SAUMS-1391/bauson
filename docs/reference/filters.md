## Table of Contents

| Filter | Supported |
|---|---|
| [`filters.animation()`](#filters-animation) | Bale, Rubika, Soroush |
| [`filters.at_state()`](#filters-at_state) | Bale, Rubika, Soroush |
| [`filters.audio()`](#filters-audio) | Bale, Rubika, Soroush |
| [`filters.bot_joined()`](#filters-bot_joined) | Rubika |
| [`filters.bot_permissions_changed()`](#filters-bot_permissions_changed) | Rubika |
| [`filters.bot_removed()`](#filters-bot_removed) | Rubika |
| [`filters.callback_query()`](#filters-callback_query) | Bale, Rubika, Soroush |
| [`filters.caption()`](#filters-caption) | Bale, Rubika, Soroush |
| [`filters.channel()`](#filters-channel) | Bale, Rubika, Soroush |
| [`filters.chat_id()`](#filters-chat_id) | Bale, Rubika, Soroush |
| [`filters.command()`](#filters-command) | Bale, Rubika, Soroush |
| [`filters.contact()`](#filters-contact) | Bale, Rubika, Soroush |
| [`filters.document()`](#filters-document) | Bale, Rubika, Soroush |
| [`filters.edited_message()`](#filters-edited_message) | Rubika |
| [`filters.endpoint()`](#filters-endpoint) | Rubika |
| [`filters.entity()`](#filters-entity) | Bale, Rubika, Soroush |
| [`filters.equals()`](#filters-equals) | Bale, Rubika, Soroush |
| [`filters.event()`](#filters-event) | Rubika |
| [`filters.file()`](#filters-file) | Rubika |
| [`filters.forward()`](#filters-forward) | Bale, Rubika, Soroush |
| [`filters.group()`](#filters-group) | Bale, Rubika, Soroush |
| [`filters.inline_message()`](#filters-inline_message) | Rubika |
| [`filters.inline_query()`](#filters-inline_query) | Rubika |
| [`filters.invoice()`](#filters-invoice) | Bale, Rubika |
| [`filters.is_admin()`](#filters-is_admin) | Bale, Rubika |
| [`filters.is_creator()`](#filters-is_creator) | Bale, Rubika |
| [`filters.is_joined()`](#filters-is_joined) | Bale, Rubika |
| [`filters.is_member()`](#filters-is_member) | Bale, Rubika |
| [`filters.is_referral()`](#filters-is_referral) | Bale, Rubika, Soroush |
| [`filters.is_restricted()`](#filters-is_restricted) | Bale, Rubika |
| [`filters.left_member()`](#filters-left_member) | Bale, Rubika |
| [`filters.location()`](#filters-location) | Bale, Rubika, Soroush |
| [`filters.new_member()`](#filters-new_member) | Bale, Rubika |
| [`filters.new_message()`](#filters-new_message) | Rubika |
| [`filters.not_is_joined()`](#filters-not_is_joined) | Bale, Rubika |
| [`filters.photo()`](#filters-photo) | Bale, Rubika, Soroush |
| [`filters.pre_checkout_query()`](#filters-pre_checkout_query) | Bale, Rubika |
| [`filters.private()`](#filters-private) | Bale, Rubika, Soroush |
| [`filters.regex()`](#filters-regex) | Bale, Rubika, Soroush |
| [`filters.removed_message()`](#filters-removed_message) | Rubika |
| [`filters.reply()`](#filters-reply) | Bale, Rubika, Soroush |
| [`filters.selection_item()`](#filters-selection_item) | Rubika |
| [`filters.selection_search()`](#filters-selection_search) | Rubika |
| [`filters.started()`](#filters-started) | Rubika |
| [`filters.sticker()`](#filters-sticker) | Bale, Rubika, Soroush |
| [`filters.stopped()`](#filters-stopped) | Rubika |
| [`filters.successful_payment()`](#filters-successful_payment) | Bale, Rubika |
| [`filters.text()`](#filters-text) | Bale, Rubika, Soroush |
| [`filters.updated_payment()`](#filters-updated_payment) | Rubika |
| [`filters.user_id()`](#filters-user_id) | Bale, Rubika, Soroush |
| [`filters.video()`](#filters-video) | Bale, Rubika, Soroush |
| [`filters.voice()`](#filters-voice) | Bale, Rubika, Soroush |
---

# Filters

Unified reference for filter factories exposed by the three platform packages. A filter is listed once, and `Supported` identifies the platforms where the factory is declared in the supplied source.

## General Notes

- Import the filter collection with `from bauson.bale import filters`.
- Filter factories return `Filter` instances, which support `&`, `|`, and `~`.
- Filters that perform API or state lookups are asynchronous: `is_joined`, `not_is_joined`, `is_admin`, `is_member`, `is_creator`, `is_restricted`, and `at_state`.
- The filter composition system supports both synchronous and asynchronous filters. A composed filter becomes asynchronous if at least one operand is asynchronous.
- `filters.text()` and `filters.caption()` accept either a regular-expression string or a compiled regular expression.
- `filters.command()` expects the command name without `/`. For example, use `filters.command("start")`, not `filters.command("/start")`.
- `filters.is_joined()` requires the user to have an accepted membership status in every supplied chat. `filters.not_is_joined()` also checks every supplied chat.
- Membership filters use Bale chat-member status values. `is_admin()` accepts both `administrator` and `creator`; `is_creator()` checks only `creator`; `is_member()` checks only `member`; and `is_restricted()` checks only `restricted`.
---

## Filter Categories

- Member and Chat Membership Filters.
- Update Content Filters.
- State Filters.
- Chat Type Filters.

## `filters.animation`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.animation()` |
| Rubika | `filters.animation()` |
| Soroush | `filters.animation()` |

Checks whether the update contains an animation.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.animation())
async def received_animation(update):
    await bot.reply("Animation received.")
```

## `filters.at_state`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.at_state(manager: StateManager, state: str=None)` |
| Rubika | `filters.at_state(manager: StateManager, state=None)` |
| Soroush | `filters.at_state(manager: StateManager, state: str=None)` |

Checks the state associated with the update's user using the provided `StateManager`.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `manager` | Required | `StateManager` | — | The `StateManager` instance used to retrieve the user's state. |
| `state` | Optional | `str` | `None` | State name to match. If omitted, accepts any non-`None` state. |

**Returns**

`Filter` (asynchronous).

**Example**
```python
@bot.on_update(filters.at_state(state_manager, "waiting_for_name"))
async def get_name(update):
    await bot.reply("Please enter your name.")
```

## General Notes
- Import the filter collection with `from bauson.bale import filters`.
- Filter factories return `Filter` instances, which support `&`, `|`, and `~`.
- Filters that perform API or state lookups are asynchronous: `is_joined`, `not_is_joined`, `is_admin`, `is_member`, `is_creator`, `is_restricted`, and `at_state`.
- The filter composition system supports both synchronous and asynchronous filters. A composed filter becomes asynchronous if at least one operand is asynchronous.
- `filters.text()` and `filters.caption()` accept either a regular-expression string or a compiled regular expression.
- `filters.command()` expects the command name without `/`. For example, use `filters.command("start")`, not `filters.command("/start")`.
- `filters.is_joined()` requires the user to have an accepted membership status in every supplied chat. `filters.not_is_joined()` also checks every supplied chat.
- Membership filters use Bale chat-member status values. `is_admin()` accepts both `administrator` and `creator`; `is_creator()` checks only `creator`; `is_member()` checks only `member`; and `is_restricted()` checks only `restricted`.

## `filters.audio`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.audio()` |
| Rubika | `filters.audio()` |
| Soroush | `filters.audio()` |

Checks whether the update contains an audio file.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.audio())
async def received_audio(update):
    await bot.reply("Audio received.")
```

## `filters.callback_query`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.callback_query(button_data: str=None)` |
| Rubika | `filters.callback_query(button_data=None)` |
| Soroush | `filters.callback_query(button_data: str=None)` |

Checks whether the update contains a callback query. If `button_data` is provided, the callback data must match it exactly.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `button_data` | Optional | `str` | `None` | Exact callback data to match. |

**Returns**

`Filter`.

**Example**
```python
@bot.on_update(filters.callback_query("confirm"))
async def confirm_callback(update):
    await bot.answer_callback_query(update.callback_query.id, "Confirmed")
```

## `filters.caption`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.caption(pattern=None)` |
| Rubika | `filters.caption(pattern=None)` |
| Soroush | `filters.caption(pattern=None)` |

Checks whether the update contains a caption. If `pattern` is provided, the caption must match the regular expression.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `pattern` | Optional | Not annotated in signature | `None` | A regular-expression string or compiled regular expression. |

**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.caption())
async def handle_caption(update):
    await bot.reply("This media has a caption.")
```

## `filters.channel`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.channel()` |
| Rubika | `filters.channel()` |
| Soroush | `filters.channel()` |

Accepts updates whose `chat_type` is `channel`.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.channel())
async def channel_post(update):
    await bot.reply("Channel update received.")
```

## `filters.chat_id`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.chat_id(id: Union[str, int])` |
| Rubika | `filters.chat_id(id)` |
| Soroush | `filters.chat_id(id: Union[str, int])` |

Accepts updates from the specified chat ID.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `id` | Required | `Union[str, int]` | — | Numeric chat ID. A numeric string is also accepted. |

**Returns**

`Filter`.

**Raises**

`ValueError` if `id` is not numeric.

**Example**

```python
@bot.on_update(filters.chat_id(123456789))
async def specific_chat(update):
    await bot.reply("This is the selected chat.")
```

## `filters.command`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.command(command: str=None)` |
| Rubika | `filters.command(command=None)` |
| Soroush | `filters.command(command: str=None)` |

Checks whether the message is a command. When `command` is omitted, any text beginning with `/` is accepted. When provided, the command name must match exactly, with or without arguments.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `command` | Optional | `str` | `None` | Command name without the leading `/`. |

**Returns**

`Filter`.

**Raises**

`ValueError` if `command` starts with `/`.

**Example**
```python
@bot.on_update(filters.command("start"))
async def start(update):
    await bot.reply("Welcome!")
```

## `filters.contact`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.contact(phone_number: str=None)` |
| Rubika | `filters.contact(phone_number=None)` |
| Soroush | `filters.contact(phone_number: str=None)` |

Checks whether the update contains a contact. If `phone_number` is provided, the contact's phone number must match exactly.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `phone_number` | Optional | `str` | `None` | Exact phone number to match. |

**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.contact())
async def received_contact(update):
    await bot.reply("Contact received.")
```

## `filters.document`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.document()` |
| Rubika | `filters.document()` |
| Soroush | `filters.document()` |

Checks whether the update contains a document.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.document())
async def received_document(update):
    await bot.reply("Document received.")
```

## `filters.entity`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.entity()` |
| Rubika | `filters.entity(*args, **kwargs)` |
| Soroush | `filters.entity()` |

Checks whether the update contains message entities.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `*args` | Variadic | Not annotated in signature | Variadic | This argument appears in the signature, but the original reference says there are no parameters and does not describe its use. Present in Rubika; not listed for Bale, Soroush. |
| `**kwargs` | Variadic | Not annotated in signature | Variadic | This argument appears in the signature, but the original reference says there are no parameters and does not describe its use. Present in Rubika; not listed for Bale, Soroush. |
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.entity())
async def entities_received(update):
    await bot.reply("Message entities detected.")
```

## `filters.equals`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.equals(text: str)` |
| Rubika | `filters.equals(text)` |
| Soroush | `filters.equals(text: str)` |

Checks whether the message text exactly matches the supplied text.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `text` | Required | `str` | — | The exact text to match. |

**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.equals("Hello"))
async def handle_exact_text(update):
    await bot.reply("Exact match!")
```

## `filters.forward`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.forward()` |
| Rubika | `filters.forward()` |
| Soroush | `filters.forward()` |

Checks whether the update contains a forwarded message by testing `forward_date`.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.forward())
async def forwarded(update):
    await bot.reply("Forwarded message received.")
```

## `filters.group`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.group()` |
| Rubika | `filters.group()` |
| Soroush | `filters.group()` |

Accepts updates whose `chat_type` is `group`.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.group())
async def group_message(update):
    await bot.reply("This is a group.")
```

## `filters.invoice`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.invoice()` |
| Rubika | `filters.invoice()` |

Checks whether the update contains an invoice.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.invoice())
async def invoice_received(update):
    await bot.reply("Invoice received.")
```

## `filters.is_admin`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.is_admin()` |
| Rubika | `filters.is_admin(*chat_ids)` |

Checks whether the user has either the `administrator` or `creator` status in the current non-private chat. The check is performed through `get_chat_member`.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `*chat_ids` | Variadic | Not annotated in signature | Variadic | This argument appears in the signature, but the original reference says there are no parameters and does not describe its use. Present in Rubika; not listed for Bale, Soroush. |
**Returns**

`Filter` (asynchronous).

**Example**

```python
@bot.on_update(filters.is_admin())
async def admin_only(update):
    await bot.reply("Administrator command.")
```

## `filters.is_creator`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.is_creator()` |
| Rubika | `filters.is_creator(*chat_ids)` |

Checks whether the user has the `creator` status in the current non-private chat.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `*chat_ids` | Variadic | Not annotated in signature | Variadic | This argument appears in the signature, but the original reference says there are no parameters and does not describe its use. Present in Rubika; not listed for Bale, Soroush. |
**Returns**

`Filter` (asynchronous).

**Example**

```python
@bot.on_update(filters.is_creator())
async def creator_only(update):
    await bot.reply("Chat creator detected.")
```

## `filters.is_joined`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.is_joined(*chat_ids: Union[str, int])` |
| Rubika | `filters.is_joined(*chat_ids)` |

Asynchronously checks whether the user is a member, creator, or administrator in **all** specified chats.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `*chat_ids` | Required | `Union[str, int]` | — | One or more numeric chat IDs or chat usernames beginning with `@`. |

**Returns**

`Filter` (asynchronous).

**Raises**

`ValueError` if no chat IDs are provided or an ID is neither numeric nor prefixed with `@`.

**Example**
```python
@bot.on_update(filters.is_joined("@channel_one", -100123456789))
async def joined_all(update):
    await bot.reply("You are a member of all required chats.")
```

## `filters.is_member`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.is_member()` |
| Rubika | `filters.is_member(*chat_ids)` |

Checks whether the user has the `member` status in the current non-private chat.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `*chat_ids` | Variadic | Not annotated in signature | Variadic | This argument appears in the signature, but the original reference says there are no parameters and does not describe its use. Present in Rubika; not listed for Bale, Soroush. |
**Returns**

`Filter` (asynchronous).

**Example**

```python
@bot.on_update(filters.is_member())
async def members_only(update):
    await bot.reply("Member access granted.")
```

## `filters.is_referral`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.is_referral()` |
| Rubika | `filters.is_referral()` |
| Soroush | `filters.is_referral()` |

Checks whether the message is a `/start` command followed by an additional payload.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.is_referral())
async def referral(update):
    await bot.reply("Referral start detected.")
```

## `filters.is_restricted`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.is_restricted()` |
| Rubika | `filters.is_restricted(*chat_ids)` |

Checks whether the user has the `restricted` status in the current non-private chat.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `*chat_ids` | Variadic | Not annotated in signature | Variadic | This argument appears in the signature, but the original reference says there are no parameters and does not describe its use. Present in Rubika; not listed for Bale, Soroush. |
**Returns**

`Filter` (asynchronous).

**Example**

```python
@bot.on_update(filters.is_restricted())
async def restricted_user(update):
    await bot.reply("This user has restricted status.")
```

## `filters.left_member`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.left_member()` |
| Rubika | `filters.left_member()` |

Checks whether `left_chat_member` is not `None`.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.left_member())
async def member_left(update):
    await bot.reply("A member left the chat.")
```

## `filters.location`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.location()` |
| Rubika | `filters.location()` |
| Soroush | `filters.location()` |

Checks whether the update contains a location.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.location())
async def received_location(update):
    await bot.reply("Location received.")
```

## `filters.new_member`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.new_member()` |
| Rubika | `filters.new_member()` |

Checks whether `new_chat_members` is not `None`.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.new_member())
async def welcome_new_member(update):
    await bot.reply("Welcome!")
```

## `filters.not_is_joined`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.not_is_joined(*chat_ids: Union[str, int])` |
| Rubika | `filters.not_is_joined(*chat_ids)` |

Asynchronously checks whether the user is not a member, creator, or administrator in **all** specified chats.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `*chat_ids` | Required | `Union[str, int]` | — | One or more numeric chat IDs or chat usernames beginning with `@`. |

**Returns**

`Filter` (asynchronous).

**Raises**

`ValueError` if no chat IDs are provided or an ID is neither numeric nor prefixed with `@`.

**Example**
```python
@bot.on_update(filters.not_is_joined("@channel_one"))
async def not_joined(update):
    await bot.reply("You are not a member of the channel.")
```

## `filters.photo`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.photo()` |
| Rubika | `filters.photo()` |
| Soroush | `filters.photo()` |

Checks whether the update contains a photo.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.photo())
async def received_photo(update):
    await bot.reply("Photo received.")
```

## `filters.pre_checkout_query`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.pre_checkout_query()` |
| Rubika | `filters.pre_checkout_query()` |

Checks whether the update contains a pre-checkout query.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.pre_checkout_query())
async def checkout(update):
    await bot.answer_pre_checkout_query(
        update.pre_checkout_query.id,
        ok=True
    )
```

## `filters.private`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.private() -> Callable` |
| Rubika | `filters.private()` |
| Soroush | `filters.private()` |

Accepts updates whose `chat_type` is `private`.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.private())
async def private_message(update):
    await bot.reply("This is a private chat.")
```

## `filters.regex`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.regex(pattern)` |
| Rubika | `filters.regex(pattern)` |
| Soroush | `filters.regex(pattern)` |

An alias for `filters.text(pattern)`. Checks the message text against a regular expression.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `pattern` | Required | Not annotated in signature | — | A regular-expression string or compiled regular expression. |

**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.regex(r"\d+"))
async def handle_number(update):
    await bot.reply("Your message contains a number.")
```

## `filters.reply`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.reply()` |
| Rubika | `filters.reply()` |
| Soroush | `filters.reply()` |

Checks whether the update is a reply to another message.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.reply())
async def reply_received(update):
    await bot.reply("You replied to a message.")
```

## `filters.sticker`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.sticker()` |
| Rubika | `filters.sticker()` |
| Soroush | `filters.sticker()` |

Checks whether the update contains a sticker.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.sticker())
async def received_sticker(update):
    await bot.reply("Sticker received.")
```

## `filters.successful_payment`

**Supported:** Bale, Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.successful_payment()` |
| Rubika | `filters.successful_payment()` |

Checks whether the update contains a successful payment.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.successful_payment())
async def payment_received(update):
    await bot.reply("Payment received.")
```

## `filters.text`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.text(pattern=None) -> Callable` |
| Rubika | `filters.text(pattern=None) -> Callable` |
| Soroush | `filters.text(pattern=None) -> Callable` |

Checks whether the update contains text. If `pattern` is provided, the text must match the regular expression.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `pattern` | Optional | Not annotated in signature | `None` | A regular-expression string or compiled regular expression. |

**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.text())
async def handle_text(update):
    await bot.reply("You sent a text message.")
```
```python
@bot.on_update(filters.text(r"^hello"))
async def handle_hello(update):
    await bot.reply("Hello!")
```

## `filters.user_id`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.user_id(id: Union[str, int])` |
| Rubika | `filters.user_id(id)` |
| Soroush | `filters.user_id(id: Union[str, int])` |

Accepts updates from the specified user ID.

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
|---|---|---|---|---|
| `id` | Required | `Union[str, int]` | — | Numeric user ID. A numeric string is also accepted. |

**Returns**

`Filter`.

**Raises**

`ValueError` if `id` is not numeric.

**Example**

```python
@bot.on_update(filters.user_id(123456789))
async def specific_user(update):
    await bot.reply("Your ID matches.")
```

## `filters.video`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.video()` |
| Rubika | `filters.video()` |
| Soroush | `filters.video()` |

Checks whether the update contains a video.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.video())
async def received_video(update):
    await bot.reply("Video received.")
```

## `filters.voice`

**Supported:** Bale, Rubika, Soroush

**Signatures**

| Platform | Signature |
| --- | --- |
| Bale | `filters.voice()` |
| Rubika | `filters.voice()` |
| Soroush | `filters.voice()` |

Checks whether the update contains a voice message.

**Parameters**

None.
**Returns**

`Filter`.

**Example**

```python
@bot.on_update(filters.voice())
async def received_voice(update):
    await bot.reply("Voice message received.")
```

## `filters.bot_joined`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.bot_joined()` |

**Parameters**

None.

## `filters.bot_permissions_changed`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.bot_permissions_changed()` |

**Parameters**

None.

## `filters.bot_removed`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.bot_removed()` |

**Parameters**

None.

## `filters.edited_message`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.edited_message()` |

**Parameters**

None.

## `filters.endpoint`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.endpoint(endpoint_type)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `endpoint_type` | Required | Not annotated in signature | — | Not documented in the supplied reference. Present in Rubika; not listed for Bale, Soroush. |

## `filters.event`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.event(event_type=None)` |

**Parameters**

| Parameter name | Required/Optional | Type | Default | Description |
| --- | --- | --- | --- | --- |
| `event_type` | Optional | Not annotated in signature | None | Not documented in the supplied reference. Present in Rubika; not listed for Bale, Soroush. |

## `filters.file`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.file()` |

**Parameters**

None.

## `filters.inline_message`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.inline_message()` |

**Parameters**

None.

## `filters.inline_query`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.inline_query()` |

**Parameters**

None.

## `filters.new_message`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.new_message()` |

**Parameters**

None.

## `filters.removed_message`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.removed_message()` |

**Parameters**

None.

## `filters.selection_item`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.selection_item()` |

**Parameters**

None.

## `filters.selection_search`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.selection_search()` |

**Parameters**

None.

## `filters.started`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.started()` |

**Parameters**

None.

## `filters.stopped`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.stopped()` |

**Parameters**

None.

## `filters.updated_payment`

**Supported:** Rubika

**Signatures**

| Platform | Signature |
| --- | --- |
| Rubika | `filters.updated_payment()` |

**Parameters**

None.
