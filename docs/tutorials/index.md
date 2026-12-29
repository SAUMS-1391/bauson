# Bauson Tutorials

A practical, step-by-step learning path for building bots with **Bauson**.

This tutorial collection follows the current package source and uses the same overall workflow across Bale, Rubika, and Soroush Plus where the platform APIs allow it.

## Learning Path

Read the lessons in order the first time. Each lesson builds on concepts introduced earlier.

| # | Lesson | What you will learn |
| ---: | --- | --- |
| 01 | [Why Bauson?](01-why-bauson.md) | The package structure, supported platforms, and core concepts |
| 02 | [Installation and Imports](02-installation-and-import.md) | Installing Bauson and importing a platform client |
| 03 | [Your First Bot](03-your-first-bot.md) | Creating a client, registering handlers, and replying to messages |
| 04 | [Handling Updates](04-handling-updates.md) | Reading incoming updates and understanding handler execution |
| 05 | [Filters](05-filters.md) | Selecting updates with built-in and combined filters |
| 06 | [Sending Messages](06-sending-messages.md) | Sending, replying to, editing, and deleting messages |
| 07 | [Sending Media](07-sending-media.md) | Sending photos, videos, audio, and documents |
| 08 | [Keyboards](08-keyboards.md) | Building reply and inline keyboards |
| 09 | [Getting Input](09-getting-input.md) | Waiting for a user's next response with `bot.input()` |
| 10 | [Multi-step Flows](10-multi-step-flows.md) | Managing per-user state and expiration |
| 11 | [Rate Limiting](11-rate-limiting.md) | Limiting handler activity and outgoing API requests |
| 12 | [Running Your Bot](12-running-your-bot.md) | Polling, webhooks, and clean shutdown |
| 13 | [Switching Platforms](13-switching-platforms.md) | Moving a project between Bale, Rubika, and Soroush Plus |
| 14 | [Building a Mini Bot](14-building-a-mini-bot.md) | Combining the concepts in a small working project |

## Prerequisites

You should be comfortable with:

- Basic Python syntax, functions, and imports.
- Installing packages with `pip`.
- The basics of `async` and `await`.
- Creating a bot and obtaining its API token from the relevant messenger.

You do not need to know every platform's Bot API before starting. The lessons introduce Bauson's common interface and point out platform-specific differences when they matter.

## How the Examples Are Organized

### Platform imports

Each platform exposes its own `BotClient`, `filters`, `models`, `keyboards`, and `enums` modules.

For example, the Bale client is imported with:

```python
from bauson.bale import BotClient, filters
```

The Rubika and Soroush Plus equivalents are:

```python
from bauson.rubika import BotClient, filters
```

```python
from bauson.soroush import BotClient, filters
```

### Tokens and configuration

Replace every `YOUR_BOT_TOKEN` placeholder with the token for the selected platform. Never publish a real token in source control, screenshots, logs, or public messages.

### Shared interface does not mean identical APIs

Bauson provides a familiar interface across platforms, but each messenger has its own API capabilities and data model. A method or filter may be available on one platform and unavailable or different on another. Check the unified API reference and its support tables before relying on a platform-specific feature.

## Recommended Reading Strategy

1. Complete lessons 01–04 to understand the client and update lifecycle.
2. Complete lessons 05–09 to build interactive bots.
3. Complete lessons 10–12 to manage state, traffic, and runtime behavior.
4. Complete lessons 13–14 to move between platforms and build a complete example.

## Reference Material

Use the [API Reference](../reference/index.md) for method signatures, parameters, models, filters, keyboards, and platform support.

Use [Additional Notes](../additional-notes/index.md) for deeper explanations of Bauson's internal behavior and shared components.
