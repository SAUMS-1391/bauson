# Rate Limiting

Bauson has two separate rate-control layers:

1. A token-bucket limiter used by client API operations.
2. The `on_limit()` decorator used to limit handler executions per user.

They should not be treated as interchangeable.

## Client Token Bucket

The shared `Limiter` class is initialized with:

```python
Limiter(limit=20, rate=20)
```

| Attribute | Meaning |
| --- | --- |
| `capacity` | Maximum token bucket capacity |
| `rate` | Tokens restored per second |
| `tokens` | Current token balance |
| `updated_at` | Last refill timestamp |

The limiter uses `time.monotonic()` and an `asyncio.Lock`.

### Acquire behavior

`await limiter.acquire()`:

1. Calculates elapsed time since the last update.
2. Refills tokens according to `rate`.
3. Caps the balance at `capacity`.
4. Consumes one token if available.
5. Otherwise sleeps for the calculated refill interval and retries.

The client constructors expose this configuration through `limit` and `limit_rate`.

```python
bot = BotClient(
    TOKEN,
    limit=20,
    limit_rate=20,
)
```

These values are positive integers in the shared limiter implementation.

## Handler Rate Limit: `on_limit()`

`on_limit()` tracks calls by user ID over a sliding time window.

```python
@bot.on_update(filters.text())
@bot.on_limit(time=60, count=5)
async def handle_text(update):
    await bot.reply("Accepted")
```

- `time`: window duration in seconds.
- `count`: maximum accepted executions in the window.
- `delete_message`: whether to attempt deletion after the limit is exceeded.
- `text`: warning message; `{rest_time}` is replaced with the remaining seconds.

The handler limiter stores timestamps in memory. It is not distributed across processes.

## HTTP 429 Responses

A messenger can return HTTP/API error code `429` when its API rate limit is exceeded.

The clients do not all handle this identically.

### Bale

The Bale request path retries 429 responses. It uses the API's `parameters.retry_after` when available and otherwise applies a capped exponential delay. After retries are exhausted, it raises `RateLimitError`.

### Soroush Plus

The Soroush Plus request path also retries 429 responses using `retry_after` when present or a capped exponential fallback, then raises `RateLimitError` when retries are exhausted.

### Rubika

The Rubika request path maps HTTP status `429` to `RateLimitError`. The inspected implementation does not use the same automatic retry loop as Bale and Soroush Plus.

Do not assume identical retry timing across platforms.

## Understanding `retry_after`

Some API error payloads include:

```json
{
  "parameters": {
    "retry_after": 5
  }
}
```

The value indicates how long the client should wait before retrying. Bauson's error formatter can display this field when it is present in an `APIError` payload.

## Avoid Layer Confusion

| Problem | Appropriate mechanism |
| --- | --- |
| Too many outgoing API requests | Client token bucket |
| One user spamming a command | `on_limit()` |
| Several application instances sharing a limit | External shared store |
| API returns 429 | Platform request handling and `RateLimitError` |

## Operational Guidance

- Keep handler limits aligned with the user experience.
- Avoid adding your own retry loop around a method that already retries 429 responses without checking the client behavior.
- Use bounded retries and delays in application-level jobs.
- Do not retry invalid requests or authentication errors as if they were rate limits.
- Use a shared datastore if limits must apply across multiple processes.
- Log rate-limit events without exposing tokens or sensitive payloads.
