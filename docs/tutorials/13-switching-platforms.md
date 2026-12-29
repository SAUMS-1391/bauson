# 13. Switching Platforms

Bauson uses separate platform namespaces for Bale, Rubika, and Soroush Plus. The overall bot structure is familiar across the three clients, but their API support and model details are not identical.

## Change the Import

A basic platform switch starts by changing the import.

### Bale

```python
from bauson.bale import BotClient, filters
```

### Rubika

```python
from bauson.rubika import BotClient, filters
```

### Soroush Plus

```python
from bauson.soroush import BotClient, filters
```

The import selects the implementation that communicates with the selected messenger.

## Keep the Application Structure Familiar

The same handler pattern is used by all three namespaces:

```python
bot = BotClient(TOKEN)


@bot.on_update(filters.command("start"))
async def start(update):
    await bot.reply("Welcome!")


bot.run()
```

The example illustrates the shared workflow. Always verify that the methods and arguments used by your real application are implemented by the target platform.

## Review These Areas Before Switching

### 1. Methods

A method may have:

- The same name and compatible arguments on all platforms.
- The same name but different optional parameters.
- A platform-specific implementation.
- A compatibility stub that raises `NotImplementedError`.

Do not infer support from the presence of a method name alone.

### 2. Filters

The basic filters for text, commands, chat types, common media, callback queries, user IDs, chat IDs, and state checks are shared.

Other filters are not universal. For example, Rubika exposes additional inline-query, selection, and event filters. Bale and Rubika expose some membership-related filters that are not present in the Soroush Plus filter module.

### 3. Keyboards

The basic `Keyboard`, `KeyboardRow`, `KeyboardButton`, `InLine`, `InLineRow`, and `InLineButton` builders have similar roles.

Advanced button options differ. Rubika includes selection and picker builders; Bale and Soroush Plus accept different sets of button options.

### 4. Models

Common top-level `Update` properties help keep handlers readable. Nested message, file, user, and chat models still contain platform-specific details.

Recheck code that reads nested attributes or interprets file metadata.

### 5. Runtime Options

Polling and webhook support exist across the clients, but their arguments and registration details are not fully identical. For example, the current Rubika implementation does not accept the same webhook secret option as Bale and Soroush Plus.

## Use the Unified API Reference

Before switching, open the relevant sections in the unified API reference:

- `methods.md` for method signatures and support.
- `filters.md` for filter availability.
- `keyboards.md` for button and keyboard differences.
- `models.md` for platform-specific data fields.
- `api-matrix.md` for a quick support overview.

## A Safe Migration Checklist

1. Change the import to the target platform namespace.
2. Replace the token with a token for that messenger.
3. Review every API method used by the application.
4. Review filters and keyboard options.
5. Inspect any code that reads nested model attributes.
6. Review polling or webhook configuration.
7. Test message sending, replies, media, and callbacks in the target messenger.

## Do Not Assume Complete Interchangeability

Bauson aims to make common bot code familiar across platforms. It does not make the underlying messenger APIs identical. Platform support tables and method references are the source of truth for individual operations.

## Next Step

Continue to [Building a Mini Bot](14-building-a-mini-bot.md) to combine handlers, filters, `input()`, and rate limiting in one small project.
