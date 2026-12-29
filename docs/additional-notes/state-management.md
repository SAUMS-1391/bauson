# State Management

`StateManager` is a small asynchronous in-memory store for associating a state value with a user and chat.

It is useful for routing later updates in a multi-step interaction.

## Import and Create

```python
from bauson.state import StateManager

states = StateManager()
```

Constructor:

```python
StateManager(auto_clear=True)
```

When `auto_clear=True`, a background cleanup task removes expired entries. The default is enabled.

## State Key

The manager uses this key:

```text
(user_id, chat_id)
```

The same user can therefore have separate states in different chats.

An update without `user_id` cannot be assigned a state. `set_state_for()` raises `ValueError` in that case.

## Store a State

```python
await states.set_state_for(
    update,
    "waiting_for_email",
    expire=300,
)
```

`expire` is a positive finite number of seconds. The default is 300 seconds.

The manager uses a monotonic clock for expiration, so wall-clock changes do not extend or shorten an active TTL unexpectedly.

## Read a State

```python
state = await states.get_state_for(update)
```

Returns the stored state value, or `None` when no active state exists.

An expired entry is removed when accessed, even if automatic cleanup is disabled.

## Clear a State

```python
await states.clear_state_for(update)
```

Clearing an update without a user ID is a no-op.

## Route with `filters.at_state()`

```python
@bot.on_update(filters.at_state(states, "waiting_for_email"), filters.text())
async def receive_email(update):
    email = update.text
    await states.clear_state_for(update)
    await bot.reply("Email received.")
```

The state filter checks the manager using the same user/chat identity as the update.

## A Small Flow

```python
@bot.on_update(filters.command("register"))
async def register(update):
    await states.set_state_for(update, "waiting_for_name", expire=300)
    await bot.reply("Send your name.")


@bot.on_update(filters.at_state(states, "waiting_for_name"), filters.text())
async def receive_name(update):
    name = update.text
    await states.set_state_for(update, "waiting_for_email", expire=300)
    await bot.reply(f"Thanks, {name}. Now send your email.")


@bot.on_update(filters.at_state(states, "waiting_for_email"), filters.text())
async def receive_email(update):
    email = update.text
    await states.clear_state_for(update)
    await bot.reply("Registration information received.")
```

This example demonstrates routing only. A production application should validate and persist collected data in its own data layer.

## Cleanup and Lifecycle

`StateManager` exposes:

- `close()`
- `__aenter__()`
- `__aexit__()`

Use asynchronous context management where possible:

```python
async with StateManager() as states:
    # Register and run application handlers using this manager.
    ...
```

`close()` cancels and awaits the automatic cleanup task.

## Is It an FSM?

Not by itself. `StateManager` provides:

- State storage.
- State lookup.
- State clearing.
- TTL expiration.
- Optional automatic cleanup.

It does not provide a transition graph, state classes, persistence, automatic rollback, or a workflow editor. Your handlers define transitions.

## Persistence and Multiple Processes

State is held in the Python process memory. It is lost when the process exits and is not shared with another bot process.

If state must survive restarts or be shared by multiple workers, store it in a database or shared cache and implement the appropriate state filter/adapter in your application.

## Best Practices

- Use stable, descriptive state names.
- Set an expiration for temporary conversations.
- Clear state after success, cancellation, or terminal errors.
- Validate user input before advancing.
- Store business data separately from the state marker.
- Avoid storing secrets in state values.
