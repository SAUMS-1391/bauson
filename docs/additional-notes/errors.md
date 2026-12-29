# Errors

Bauson's shared error module defines a common exception hierarchy and utilities for formatting diagnostics.

Import errors from the shared module:

```python
from bauson.errors import (
    BausonError,
    APIError,
    NetworkError,
    RateLimitError,
)
```

## Exception Hierarchy

```text
Exception
└── BausonError
    ├── APIError
    │   ├── InvalidTokenError
    │   │   └── AuthenticationError
    │   ├── RateLimitError
    │   └── InvalidRequestError
    ├── MediaError
    ├── NetworkError
    ├── UpdateError
    ├── HandlerError
    ├── FilterError
    ├── StateError
    └── TimeoutError
```

`BaleError` is an alias of `BausonError` in the current source. It is not a separate subclass.

## APIError

`APIError` stores:

| Attribute | Meaning |
| --- | --- |
| `description` | Redacted error description |
| `error_code` | Optional API error code |
| `payload` | Optional platform/API payload |

Example:

```python
try:
    await bot.send_message("Hello", chat_id=chat_id)
except APIError as exc:
    print(exc.error_code, exc.description)
```

The actual exception class raised depends on the client request implementation and the type of failure.

## Specialized Exceptions

| Exception | Intended category |
| --- | --- |
| `InvalidTokenError` | Invalid bot token/API authentication |
| `AuthenticationError` | Authentication-specific invalid-token error |
| `RateLimitError` | API rate limit response |
| `InvalidRequestError` | Invalid API request |
| `NetworkError` | Network or transport failure |
| `MediaError` | Media/file processing failure |
| `UpdateError` | Update retrieval or processing failure |
| `HandlerError` | Handler execution category |
| `FilterError` | Filter evaluation category |
| `StateError` | State-management category |
| `TimeoutError` | Timeout category |

These classes describe the shared error vocabulary. Do not assume every path raises every specialized class.

## Secret Redaction

`redact_secrets(value)` converts a value to text and redacts token-like strings and bot-token URL path segments.

Use it before writing sensitive API diagnostics to logs:

```python
from bauson.errors import redact_secrets

logger.error("%s", redact_secrets(error_message))
```

Redaction is a safety net, not permission to log credentials. Avoid logging tokens in the first place.

## `format_error()`

The shared helper:

```python
format_error(
    title,
    exc,
    *,
    context=None,
    include_traceback=True,
)
```

It formats:

- A title.
- Optional context fields.
- Exception type and message.
- API error code when available.
- `retry_after` when present in an API payload's `parameters`.
- The final traceback location.
- An optional traceback.

The formatter applies secret redaction to relevant text.

## Catch Narrowly

Prefer catching the exception you can handle:

```python
try:
    await bot.send_message("Hello", chat_id=chat_id)
except RateLimitError:
    logger.warning("The messenger rate-limited this request.")
except NetworkError:
    logger.exception("Network request failed.")
except APIError as exc:
    logger.error("API error %s: %s", exc.error_code, exc.description)
```

Do not swallow every exception silently. Unexpected programming errors should remain visible during development.

## Platform Differences

Bale, Rubika, and Soroush Plus have different request/response formats. Their clients map API and transport failures into the shared exception vocabulary in different code paths.

Use the exception hierarchy for broad handling, then inspect `error_code`, `description`, and `payload` for platform-specific diagnosis.
