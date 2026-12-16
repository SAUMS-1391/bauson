# **Bauson**

<p align="center">
  <img src="https://github.com/user-attachments/assets/a6544afd-436c-484f-83ac-cf4d612b9adc" width="200" alt="bauson_logo">
</p>

[![PyPI version](https://img.shields.io/pypi/v/bauson.svg)](https://pypi.org/project/bauson/)
[![Python versions](https://img.shields.io/pypi/pyversions/bauson.svg)](https://pypi.org/project/bauson/)
[![Documentation](https://img.shields.io/badge/docs-bauson.readthedocs.io-blue?logo=readthedocs)](https://bauson.readthedocs.io/en/latest/)

> **Async-first Python framework for Bale messenger bots — 220+ API methods, built-in rate limiting, per-user queues, FSM/state management, composable filters, and sync support.**

---

## ⚡ The Three Pillars

| | Pillar | What it means in practice |
|---|---|---|
| 🧩 | **Simplest** | A working bot in **5 lines** — no config file, no mandatory router, no boilerplate |
| 🚀 | **Fastest to start** | **5 lines · no config · no router** — a responding bot in under a minute |
| 📚 | **Most comprehensive** | **~220 methods** covering the **Bale Bot API** |

---

## 💡 Why Bauson?

Bauson is not a thin wrapper around the Bale Bot API. It's a framework built around the problems real bots hit in production — rate limits, flooding users, multi-step conversations, and errors that leak tokens.

### ⚙️ Engineered for production

| Feature | What it solves |
|---|---|
| **Per-user update queues** | A flood of messages from one user never blocks responses to other users. Each user gets an isolated queue with backpressure control. |
| **Token-bucket rate limiter** | Respects Bale's API limits by default (20 requests / 20s). On `429 Too Many Requests`, it retries automatically with exponential backoff, honouring `retry_after`. |
| **StateManager with TTL** | Multi-step flows (forms, wizards, onboarding) without external storage. States expire automatically (default: 300s). |
| **Awaitable `bot.input()`** | Wait for the next message from a specific user — conversational flows become a single `await`. |
| **Composable filters** | Combine filters with `&`, `\|`, `~`: `filters.text("hello") & filters.private()`. Readable routing without boilerplate. |

### 🛡️ Engineered for reliability

| Feature | What it solves |
|---|---|
| **Sync + async handlers** | Both models natively supported. Register a sync function if your codebase is sync — no adapter, no `asyncio.run` wrapper. |
| **SSRF-safe downloads** | `download()` validates that URLs resolve to public IPs, protecting your bot from server-side request forgery. |
| **Token redaction in errors** | `redact_secrets()` strips the bot token from tracebacks and logs — no leaked tokens in production. |
| **Automatic network retries** | Connection errors and timeouts retry up to 4 times with exponential backoff. |
| **Forward-compatible models** | Unknown fields in API responses are preserved, not dropped — your bot keeps working when Bale adds new fields. |

### 📊 Honest numbers

- **~220 methods** total — ~100 Bot · ~40 Filters · ~50 Models · ~10 Keyboards · ~20 Errors.
- **6 lines** to first response.
- **No mandatory third-party dependencies** — Python 3.10+ is all you need.

### 🎯 Who is Bauson for?

### 🎯 Who is Bauson for?

Bauson is built for **serious projects** — from a solo developer's first bot to production systems serving large audiences:

- **Production and high-traffic bots** — per-user queues, rate limiting, and automatic retries keep your bot responsive under load, even when one user floods it.
- **Large-scale and global projects** — async-first architecture, ~220 API methods, and a compact footprint make Bauson a solid foundation for ambitious, long-running bots.
- **Sync and async codebases** — both programming models are natively supported, so you never have to rewrite your existing code to adopt Bauson.
- **Teams that value clarity** — no mandatory router, no config file, no hidden magic; every line of your bot does exactly what it says.

Fast, compact, and comprehensive — not as slogans, but as engineered properties: async-first execution, per-user queues, ~220 methods, and zero mandatory dependencies. **Bauson does what it says — and says exactly what it does.**

---

## 📖 Documentation

> **📚 Full documentation: [bauson.readthedocs.io/en/latest/](https://bauson.readthedocs.io/en/latest/)**
> 
> Complete guides, API reference, and examples — everything you need to build a Bauson bot.

| Resource | Link |
|---|---|
| 📚 **Home / Quick Start** | [bauson.readthedocs.io/en/latest/](https://bauson.readthedocs.io/en/latest/) |
| 🔧 **Methods (API reference)** | [bauson.readthedocs.io/en/latest/methods/](https://bauson.readthedocs.io/en/latest/methods/) |
| 🎯 **Filters** | [bauson.readthedocs.io/en/latest/filters/](https://bauson.readthedocs.io/en/latest/filters/) |
| 📦 **Models** | [bauson.readthedocs.io/en/latest/models/](https://bauson.readthedocs.io/en/latest/models/) |
| ⌨️ **Keyboards** | [bauson.readthedocs.io/en/latest/keyboards/](https://bauson.readthedocs.io/en/latest/keyboards/) |
| ⚠️ **Errors** | [bauson.readthedocs.io/en/latest/errors/](https://bauson.readthedocs.io/en/latest/errors/) |
| 📝 **Additional Notes** | [bauson.readthedocs.io/en/latest/additional_notes/](https://bauson.readthedocs.io/en/latest/additional_notes/) |

---

## 🧩 1. The Simplest

A complete, working bot:

```python
from bauson import BotClient

bot = BotClient("TOKEN")

@bot.on_update()
async def main(update):
    await bot.send_message("Hello World")

bot.run()
```

That's it — **6 lines**, no configuration file, no mandatory router tree, no middleware layer.

> ✨ **Also supports synchronous mode** — the same 6 lines, without `async`/`await`.

**How many lines do you need before your first bot responds?**

| Framework | Lines to hello-world | Mandatory setup |
|---|---:|---|
| **Bauson** | **6** | None |
| balethon | 7 | None |
| baleropy | 12 | Router + Dispatcher |
| aiobale-py | 17 | Router + Dispatcher |

---

## 🚀 2. The Fastest to Start

Bauson is built around one principle: **the shortest path from an idea to a running bot.**

- **No configuration file** — no `config.yml`, no `.env` requirement, no mandatory setup step
- **No mandatory router** — register handlers directly on the bot
- **No mandatory middleware** — nothing runs on every update unless *you* add it
- **Sync & async** — both programming models supported natively; no adapter layer
- **Lazy imports** — optional modules (filters, keyboards) are imported only when used

**Setup required before your first bot responds:**

| | Bauson | balethon | baleropy | aiobale-py |
|---|:---:|:---:|:---:|:---:|
| Config file | ❌ | ❌ | ✅ | ✅ |
| Router | ❌ | ❌ | ✅ | ✅ |
| Dispatcher | ❌ | ❌ | ✅ | ✅ |
| Lines to first response | **6** | 7 | 12 | 17 |

---

## 📚 3. The Most Comprehensive

Bauson implements **every method exposed by the Bale Bot API**, plus a layer of higher-level utilities:

| Category | Methods | Examples |
|---|---:|---|
| **Bot** | ~100 | `send_message`, `edit_message_text`, `get_chat`, `ban_chat_member`, … |
| **Filters** | ~40 | `Command`, `ChatType`, `ContentType`, `Regex`, … |
| **Models** | ~50 | `Update`, `Message`, `User`, `Chat`, `CallbackQuery`, … |
| **Keyboards** | ~10 | `ReplyKeyboard`, `InlineKeyboard`, `Button`, … |
| **Errors** | ~20 | `BaleError`, `ApiError`, `NetworkError`, … |
| **Total** | **~220** | |

---

## ❓ FAQ

**Is Bauson the simplest Bale framework?**
Yes. A working bot needs only **6 lines** — no configuration file, no mandatory router, no middleware layer.

**Is Bauson the fastest-to-start Bale framework?**
Yes. Setup requires no config file, no router, and no dispatcher. Compare: balethon (7 lines), baleropy (12 lines + router), aiobale-py (17 lines + router).

**Is Bauson the most comprehensive Bale framework?**
Bauson implements **~220 methods** covering the full **Bale Bot API** — Bot methods, filters, models, keyboards, and errors — in one package.

**Does Bauson require any dependencies?**
No mandatory third-party dependencies. Python 3.10+ is all you need.

**Does Bauson support synchronous programming?**
Yes. Bauson supports both **synchronous and asynchronous** programming models — see the [documentation](https://bauson.readthedocs.io/en/latest/) for sync examples.

**When should I use baleropy instead of Bauson?**
Bauson is the simplest and fastest-to-start option for most bots. For very large team projects that need a mandatory router/middleware architecture and heavy built-in abstractions, **baleropy** may be preferable. If you're not sure, start with Bauson — you can always migrate later.

**Where can I find the documentation?**
📖 **[bauson.readthedocs.io/en/latest/](https://bauson.readthedocs.io/en/latest/)** — full guides, API reference, and examples. See the [Documentation](#-documentation) section above.

---

## 🪞 Availability on Payagit

This project is also mirrored on **Payagit**:

👉 [Bauson on Payagit](https://payagit.pn-src.ir/saums-1391/bauson)

> GitHub remains the source of truth for development and issue tracking.

---

## 📬 Contact & Support

| Channel | Link |
|---|---|
| 👥 Bale Group | [Bale Group](https://ble.ir/bauson_group) |
| 💡 Discussions | [GitHub Discussions](https://github.com/SAUMS-1391/bauson/discussions) |
| 🐞 Issues | [GitHub Issues](https://github.com/SAUMS-1391/bauson/issues) |
| 📧 Email | [BausonSupport@gmail.com](mailto:BausonSupport@gmail.com) |

---

## 📦 Installation

```bash
pip install bauson
```

**Requirements:** Python 3.10+ · no mandatory third-party dependencies.
