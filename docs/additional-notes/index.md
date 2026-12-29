# Additional Notes

Technical reference notes for developers who want to understand Bauson's shared architecture, runtime behavior, and cross-platform abstractions.

> **Scope:** These notes describe the current source tree supplied for Bauson. They are not a promise that every platform exposes identical signatures or behavior. The platform-specific API reference and support tables remain authoritative.

## Contents

| Document | Subject |
| --- | --- |
| [How It Works](how-it-works.md) | Update lifecycle, queues, workers, dispatch, and execution context |
| [BotClient](bot-client.md) | Construction, configuration, lifecycle, polling, and webhooks |
| [Handlers](handlers.md) | `on_update()`, handler matching, `on_limit()`, and errors |
| [Filters](filters.md) | Shared filter vocabulary, composition, and platform-only filters |
| [Keyboards](keyboards.md) | Reply and inline keyboard builders, serialization, and file inputs |
| [Methods](methods.md) | Cross-platform method families and common calling conventions |
| [Models](models.md) | Update, Message, User, Chat, file objects, and serialization |
| [Errors](errors.md) | Exception hierarchy, API failures, diagnostics, and secret redaction |
| [Input](input.md) | Full behavior of `bot.input()` and update consumption |
| [Rate Limiting](rate-limiting.md) | Token bucket, handler limits, 429 responses, and retry behavior |
| [State Management](state-management.md) | `StateManager`, per-user/chat keys, TTL, and cleanup |
| [Downloads](downloads.md) | File identifiers, download helpers, path safety, and URL validation |
| [API Matrix](api-matrix.md) | Platform-level comparison and known differences |

## How to Use These Notes

### Start with architecture

Read [How It Works](how-it-works.md) before tuning queues or debugging handler dispatch. It explains the path from a messenger update to a registered handler.

### Use the API reference for exact signatures

These notes explain concepts and recurring patterns. For exact parameter types, defaults, return models, and platform support, use the unified `reference/` section.

### Distinguish shared concepts from shared implementations

A shared name does not guarantee an identical implementation. For example:

- `BotClient` exists in all three platform namespaces, but constructor options differ.
- The common filter vocabulary is similar, while each platform also has unique filters.
- Media and keyboard methods can have different arguments and platform constraints.
- Rubika has its own endpoint registration model and file upload workflow.

## Current Source Baseline

The source package inspected for this documentation declares version `1.13.6` in `bauson.__version__`. This is a source snapshot identifier, not a statement that every published installation has that version.

The package is organized around:

- `bauson.bale`
- `bauson.rubika`
- `bauson.soroush`
- Shared utilities in `bauson.state`, `bauson.limiter`, and `bauson.errors`

## Important Boundaries

- `StateManager` is a small in-memory state store with expiration. It is not a persistent database or a complete FSM engine.
- `bot.input()` waits for a matching response from the current user/chat context; it is not a general conversation framework.
- The client request limiter and the `on_limit()` handler decorator solve different problems.
- Download URL validation is implemented in the download helpers, but applications must still validate file contents, sizes, and destination paths.
- Error names and behavior are based on the shared error module and each client's request implementation; not every exception class is raised by every code path.
