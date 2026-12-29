# How Bauson Works

This document describes the high-level runtime architecture shared by the Bale, Rubika, and Soroush Plus clients.

## Runtime Overview

A running bot has five main stages:

1. **Receive:** polling or webhook code receives a platform update.
2. **Normalize:** the platform module converts the payload into its `Update` model.
3. **Queue:** accepted updates enter the client's bounded processing path.
4. **Dispatch:** registered handlers are tested in registration order.
5. **Execute:** the first matching handler is invoked with the normalized update.

```text
Messenger API
     |
     v
Polling / Webhook
     |
     v
Platform Update Model
     |
     v
Bounded Update Queues
     |
     v
Per-chat/user Worker
     |
     v
Registered Handler List
     |
     v
Filters -> First Match -> Handler
     |
     v
Bot API Request
```

The diagram is conceptual. Internal queue and worker details are implementation concerns and may change between releases.

## The Client's Main Runtime Objects

### HTTP session

Each client owns an asynchronous `httpx.AsyncClient` session. It is reused for API calls and closed during client shutdown.

The client can recreate a closed session when an operation needs it, but applications should still use the lifecycle methods consistently.

### Global queue and per-user queues

The clients maintain a bounded global update queue and per-user queue/worker structures.

The constructor exposes:

| Option | Current default | Purpose |
| --- | ---: | --- |
| `global_queue_maxsize` | `5000` | Upper bound used by the global pending-update path |
| `user_queue_maxsize` | `20` | Per-user queue capacity |
| `request_timeout` | `30.0` | HTTP request timeout in seconds |

These values are resource controls, not guarantees of throughput. The appropriate settings depend on handler duration, API limits, memory, and deployment capacity.

### Request limiter

The client owns a `Limiter` instance. API operations acquire a token before making a request. See [Rate Limiting](rate-limiting.md).

### Handler registry

`on_update()` appends handler definitions to the client's handler list. Each definition contains the callable and the filters supplied to the decorator.

## Why Per-User Queues Matter

A per-user processing path helps prevent a single user's updates from being processed concurrently in an uncontrolled order.

Do not treat this as a database transaction or a guarantee of global ordering. Different users can be processed independently, and external API calls can complete at different times.

Keep handlers short when possible. Long-running work delays later updates for the same processing key.

## Dispatch Semantics

### Registration order

Handlers are evaluated in the order in which they were registered.

### First matching handler

When a handler's complete filter set matches, that handler is selected and the dispatch loop stops. Later handlers are not a broadcast list.

This behavior is important when a broad filter such as `filters.text()` could also match a command.

### Multiple filters on one handler

Filters supplied as separate arguments are an AND condition:

```python
@bot.on_update(filters.private(), filters.text())
async def private_text(update):
    await bot.reply("Private text received.")
```

All supplied filters must match.

### Combined filters

Filter objects can be combined with `&`, `|`, and `~`. See [Filters](filters.md).

## Handler Context

The clients use a `ContextVar` to track the current message/update context while a handler is executing.

Convenience methods such as `reply()` and methods with an optional `chat_id` can use that context to infer the current chat.

This context is task-local rather than a global mutable "current message". It is restored after handler execution.

### Outside a handler

When no current update context exists, a method that needs a destination cannot infer one. Pass `chat_id` explicitly.

```python
await bot.send_message("Scheduled notice", chat_id=123456)
```

## Error Isolation

The runtime catches handler/filter failures for logging and continued processing rather than requiring every handler to catch every exception itself.

Application-level exception handling is still recommended around operations where the bot needs to recover, notify a user, or record a business failure.

Use `professional=True` in supported runtime entry points when you need the client's additional diagnostic output. Avoid enabling verbose diagnostics in environments where logs may contain user data.

## Backpressure and Queue Sizing

A bounded queue protects the process from unbounded in-memory growth. If updates arrive faster than handlers can process them, the queue can fill.

When tuning:

1. Measure average and worst-case handler duration.
2. Avoid waiting on slow external services inside the main handler path.
3. Move expensive work to an application-managed background job system when appropriate.
4. Set queue sizes based on memory and acceptable backlog.
5. Monitor dropped, delayed, or failed update behavior in the selected client implementation.

Increasing queue size does not make a slow handler faster.

## Related Notes

- [BotClient](bot-client.md)
- [Handlers](handlers.md)
- [Rate Limiting](rate-limiting.md)
- [Errors](errors.md)
