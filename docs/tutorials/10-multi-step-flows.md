# 10. Multi-step Flows

Some conversations contain several steps. For example, a bot may ask for a name, then an email address, and finally a confirmation.

Bauson provides `StateManager` to store a state for a user in a chat and retrieve it during later updates.

## Import `StateManager`

```python
from bauson.state import StateManager
```

`StateManager` is a shared utility outside the platform-specific namespaces.

## Create a State Manager

```python
states = StateManager()
```

By default, automatic cleanup of expired states is enabled.

A state is associated with the pair `(user_id, chat_id)`. Different users or chats therefore have separate entries.

## Store a State

Inside a handler, store the next step:

```python
await states.set_state_for(
    update,
    "waiting_for_name",
    expire=300,
)
```

The `expire` value is the number of seconds before the state expires. It must be a positive finite number.

The update must have a user ID. Updates without a user ID cannot be stored as user state.

## Read or Clear a State

```python
current_state = await states.get_state_for(update)
```

If there is no state, or the state has expired, the method returns `None`.

Clear a state when the flow is complete:

```python
await states.clear_state_for(update)
```

## Filter Updates by State

Use `filters.at_state()` to route an update to a handler only when its stored state matches.

```python
@bot.on_update(filters.at_state(states, "waiting_for_name"), filters.text())
async def receive_name(update):
    name = update.text
    await states.clear_state_for(update)
    await bot.reply(f"Thanks, {name}!")
```

`at_state()` is asynchronous internally, and the update dispatcher supports asynchronous filters.

## A Two-Step Conversation

The following example asks for a name and then waits for the next text update.

```python
from bauson.bale import BotClient, filters
from bauson.state import StateManager

TOKEN = "YOUR_BALE_BOT_TOKEN"

bot = BotClient(TOKEN)
states = StateManager()


@bot.on_update(filters.command("start"))
async def start(update):
    await states.set_state_for(update, "waiting_for_name", expire=300)
    await bot.reply("What is your name?")


@bot.on_update(filters.at_state(states, "waiting_for_name"), filters.text())
async def receive_name(update):
    name = update.text

    await states.set_state_for(update, "waiting_for_confirmation", expire=300)
    await bot.reply(f"Your name is {name}. Send /confirm to finish.")


@bot.on_update(filters.at_state(states, "waiting_for_confirmation"), filters.command("confirm"))
async def confirm(update):
    await states.clear_state_for(update)
    await bot.reply("Your information has been confirmed.")


bot.run()
```

This is a minimal illustration of state-based routing. In a real application, store collected values in your own application data store if they must be retrieved later; `StateManager` stores the state value itself.

## Manage the State Manager Lifecycle

`StateManager` supports asynchronous context management and an explicit `close()` method.

For an application using an asynchronous entry point, manage it with `async with`:

```python
async def main():
    async with StateManager() as states:
        # Register handlers that use `states`.
        # Start and run the bot here.
        ...
```

The ellipsis is a placeholder for the handlers and runtime code in your application.

## Is This a Full FSM?

`StateManager` provides state storage, expiration, retrieval, and cleanup. It does not define a complete finite-state-machine graph, automatic transitions, or persistence across process restarts.

Your application decides which states exist and when to move between them.

## Practical Guidelines

- Use descriptive state names such as `"waiting_for_email"`.
- Set an expiration appropriate for the conversation.
- Clear state when the flow finishes or is cancelled.
- Validate every incoming value.
- Do not store secrets or large application records as state values.
- Use a persistent database when state must survive a restart.

## Next Step

Continue to [Rate Limiting](11-rate-limiting.md) to control how often users can trigger handlers and how frequently the bot sends API requests.
