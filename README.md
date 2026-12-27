# **Bauson**

<p align="center">
  <img src="https://github.com/user-attachments/assets/a6544afd-436c-484f-83ac-cf4d612b9adc" width="200" alt="bauson_logo">
</p>

> **Bauson is a highly professional async Python bot-building package for Bale, Rubika, and Soroush. It is the simplest package possible, very fast, and the most comprehensive, up-to-date package, fully aligned with the latest official docs.**

[![PyPI version](https://img.shields.io/pypi/v/bauson.svg)](https://pypi.org/project/bauson/)
[![Python versions](https://img.shields.io/pypi/pyversions/bauson.svg)](https://pypi.org/project/bauson/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/SAUMS-1391/bauson/blob/main/LICENSE)
[![Documentation](https://img.shields.io/badge/docs-bauson.readthedocs.io-blue?logo=readthedocs)](https://bauson.readthedocs.io/en/latest/)

> **Async-first Python bot framework for Bale, Rubika, and Soroush — +630 methods across three messengers, one identical `BotClient` API. Switch messengers by changing a single import. Built-in rate limiting, per-user queues, FSM/state management, composable filters, and native sync support.**

---

## ⚡ The Three Pillars

| | Pillar | What it means in practice |
|---|---|---|
| 🧩 | **Simplest** | A working bot in **6 lines** — for **Bale, Rubika, or Soroush**. No config file, no mandatory router, no boilerplate |
| 🚀 | **Fastest to start** | **6 lines · no config · no router · 3 messengers** — a responding bot in under a minute |
| 📚 | **Most comprehensive** | **+630 methods** across **Bale, Rubika, and Soroush** — the full Bot API of all three messengers in a single package |

---

## 💡 Why Bauson?

Bauson is not a thin wrapper around a single messenger's API. It is a framework built around the problems real bots hit in production — rate limits, flooding users, multi-step conversations, and errors that leak tokens — and it brings that production quality to **three messengers** with **one identical API**.

### 🌍 One package · three messengers · one API

Switch messengers by changing **a single import line**:

```python
from bauson.bale    import BotClient   # Bale
from bauson.rubika  import BotClient   # Rubika
from bauson.soroush import BotClient   # Soroush
```

Everything else — handlers, filters, `input()`, keyboards, models, errors — stays **exactly the same**. Write your bot once; run it on **Bale, Rubika, or Soroush**. No abstraction layer, no adapter, no rewrite.

### ⚙️ Engineered for production

| Feature | What it solves |
|---|---|
| **Per-user update queues** | A flood of messages from one user never blocks responses to other users. Each user gets an isolated queue with backpressure control. |
| **Token-bucket rate limiter** | Respects each messenger's API limits by default (20 requests / 20s). On `429 Too Many Requests`, it retries automatically with exponential backoff, honouring `retry_after`. |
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
| **Forward-compatible models** | Unknown fields in API responses are preserved, not dropped — your bot keeps working when a messenger adds new fields. |

### 📊 Honest numbers

- **+630 methods** total across **Bale, Rubika, and Soroush** — every Bot API method of all three messengers in one package.
- **6 lines** to first response — on any of the three messengers.
- **1 import** to switch messenger.
- **No mandatory third-party dependencies** — Python 3.10+ is all you need.

### 🎯 Who is Bauson for?

Bauson is built for **serious projects** — from a solo developer's first bot to production systems serving large audiences:

- **Multi-messenger deployments** — write once, run on **Bale, Rubika, and Soroush** with **one identical API** and a single import to switch.
- **Production and high-traffic bots** — per-user queues, rate limiting, and automatic retries keep your bot responsive under load, even when one user floods it.
- **Large-scale and global projects** — async-first architecture, **+630 methods**, and a compact footprint make Bauson a solid foundation for ambitious, long-running bots.
- **Sync and async codebases** — both programming models are natively supported, so you never have to rewrite your existing code to adopt Bauson.
- **Teams that value clarity** — no mandatory router, no config file, no hidden magic; every line of your bot does exactly what it says.

Fast, compact, and comprehensive — not as slogans, but as engineered properties: async-first execution, per-user queues, **+630 methods across Bale, Rubika, and Soroush**, and zero mandatory dependencies. **Bauson does what it says — and says exactly what it does.**

---

## 📖 Documentation

> **📚 Full documentation: [bauson.readthedocs.io/en/latest/](https://bauson.readthedocs.io/en/latest/)**
> 
> Complete guides, API reference, and examples for **Bale, Rubika, and Soroush** — everything you need to build a Bauson bot.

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

A complete, working bot — **6 lines**, no configuration file, no mandatory router tree, no middleware layer — for **each** of the three messengers.

**Bale:**
```python
from bauson.bale import BotClient

bot = BotClient("TOKEN")

@bot.on_update()
async def main(update):
    await bot.send_message("Hello World")

bot.run()
```

**Rubika:**
```python
from bauson.rubika import BotClient

bot = BotClient("TOKEN")

@bot.on_update()
async def main(update):
    await bot.send_message("Hello World")

bot.run()
```

**Soroush:**
```python
from bauson.soroush import BotClient

bot = BotClient("TOKEN")

@bot.on_update()
async def main(update):
    await bot.send_message("Hello World")

bot.run()
```

The **only** difference between the three bots above is **one import line**. Everything else — the `BotClient`, the handler decorator, `send_message`, `run()` — is **identical** across **Bale, Rubika, and Soroush**. That's it — **6 lines · no config · no router**.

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

Bauson is built around one principle: **the shortest path from an idea to a running bot — on any messenger.**

- **No configuration file** — no `config.yml`, no `.env` requirement, no mandatory setup step
- **No mandatory router** — register handlers directly on the bot
- **No mandatory middleware** — nothing runs on every update unless *you* add it
- **Sync & async** — both programming models supported natively; no adapter layer
- **One import to switch messenger** — `from bauson.{platform} import BotClient`
- **Lazy imports** — optional modules (filters, keyboards) are imported only when used

**Setup required before your first bot responds:**

| | Bauson | balethon | baleropy | aiobale-py |
|---|:---:|:---:|:---:|:---:|
| Works on Bale, Rubika, Soroush | ✅ | ❌ | ❌ | ❌ |
| Config file | ❌ | ❌ | ✅ | ✅ |
| Router | ❌ | ❌ | ✅ | ✅ |
| Dispatcher | ❌ | ❌ | ✅ | ✅ |
| Lines to first response | **6** | 7 | 12 | 17 |

---

## 📚 3. The Most Comprehensive

Bauson implements **every method exposed by the Bot API of Bale, Rubika, and Soroush**, plus a layer of higher-level utilities. **Across the three messengers, the package exposes +630 methods** — the largest single-package API surface for these messengers.

| Category | Methods | Examples |
|---|---:|---|
| **Bot methods (Bale + Rubika + Soroush)** | +350 | `send_message`, `edit_message_text`, `get_chat`, `ban_chat_member`, … |
| **Filters** | +80 | `Command`, `ChatType`, `ContentType`, `Regex`, … |
| **Models** | +150 | `Update`, `Message`, `User`, `Chat`, `CallbackQuery`, … |
| **Keyboards** | +30 | `ReplyKeyboard`, `InlineKeyboard`, `Button`, … |
| **Errors** | +20 | `BaleError`, `ApiError`, `NetworkError`, … |
| **Total** | **+630** | |

---

## ❓ FAQ

**Is Bauson the simplest multi-messenger bot framework?**
Yes. A working bot needs only **6 lines** — no configuration file, no mandatory router, no middleware layer. The **same 6 lines** work on **Bale, Rubika, and Soroush**.

**Is Bauson the fastest-to-start multi-messenger bot framework?**
Yes. Setup requires no config file, no router, and no dispatcher. Switch messengers with **one import line**: `from bauson.{platform} import BotClient`.

**Is Bauson the most comprehensive multi-messenger bot framework?**
Bauson implements **+630 methods** covering the full **Bot API of Bale, Rubika, and Soroush** — Bot methods, filters, models, keyboards, and errors — in one package.

**Does Bauson work with Bale, Rubika, and Soroush?**
Yes. All three messengers are supported with **one identical `BotClient` API**. Switch by changing a single import:

```python
from bauson.bale    import BotClient   # Bale
from bauson.rubika  import BotClient   # Rubika
from bauson.soroush import BotClient   # Soroush
```

**Does Bauson require any dependencies?**
No mandatory third-party dependencies. Python 3.10+ is all you need.

**Does Bauson support synchronous programming?**
Yes. Bauson supports both **synchronous and asynchronous** programming models — see the [documentation](https://bauson.readthedocs.io/en/latest/) for sync examples.

**What license is Bauson released under?**
**MIT** — see the [Licence](#-licence) section below.

**When should I use a single-messenger framework instead of Bauson?**
Bauson is the simplest, fastest-to-start, and most comprehensive option for most bots. For very large team projects that need a mandatory router/middleware architecture and heavy built-in abstractions, **baleropy** may be preferable. If you're not sure, start with Bauson — you can always migrate later.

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

---

## 📄 Licence

Bauson is released under the **MIT License** — one of the most permissive open-source licenses available.

- ✅ **Use** it commercially
- ✅ **Modify** it freely
- ✅ **Distribute** it
- ✅ **Use it privately**
- ✅ **Sublicense** it
- ℹ️ The only requirement is **attribution** — keep the copyright and license notice.

See [LICENSE](https://github.com/SAUMS-1391/bauson/blob/main/LICENSE) for the full text.
