# **Bauson**

![SAUMS_LOGO](https://github.com/user-attachments/assets/a6544afd-436c-484f-83ac-cf4d612b9adc)

> **Bauson is the simplest, fastest-to-start, and most comprehensive Python library for building Bale bots.**

---

## 🚀 Quick Start

```python
from bauson import BotClient

bot = BotClient("TOKEN")

@bot.on_update()
async def main(update):
    await bot.send_message("Hello World")

bot.run()
```

**📖 Full documentation: [bauson.readthedocs.io](https://bauson.readthedocs.io/)**

---

## ⚡ The Three Pillars

| | Pillar | What it means in practice |
|---|---|---|
| 🧩 | **Simplest** | A working bot in **5 lines** — no config file, no mandatory router, no boilerplate |
| 🚀 | **Fastest to start** | From `pip install` to a responding bot in under a minute |
| 📚 | **Most comprehensive** | **~220 methods** covering the **Bale Bot API** |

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

That's it — **5 lines**, no configuration file, no mandatory router tree, no middleware layer.

**How many lines do you need before your first bot responds?**

| Framework | Lines to hello-world | Mandatory setup |
|---|---:|---|
| **Bauson** | **5** | None |
| balethon | 7 | None |
| baleropy | 12 | Router + Dispatcher |
| aiobale-py | 17 | Router + Dispatcher |

---

## 🚀 2. The Fastest to Start

Bauson is built around one principle: **the shortest path from an idea to a running bot.**

- **No configuration file** — no `config.yml`, no `.env` requirement, no mandatory setup step
- **No mandatory router** — register handlers directly on the bot
- **No mandatory middleware** — nothing runs on every update unless *you* add it
- **Pure `asyncio`** — no thread-pool wrappers or synchronous shims
- **Lazy imports** — optional modules (filters, keyboards) are imported only when used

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
Yes. A working bot needs only **5 lines** — no configuration file, no mandatory router, no middleware layer. See [The Simplest](#-1-the-simplest).

**Is Bauson the fastest-to-start Bale framework?**
Yes. There is no configuration file, no mandatory router, and no mandatory middleware — you install the package and register a handler. See [The Fastest to Start](#-2-the-fastest-to-start).

**Is Bauson the most comprehensive Bale framework?**
Bauson implements **~220 methods** covering the **Bale Bot API** — Bot methods, filters, models, keyboards, and errors — in one package.

**Does Bauson support all Bale methods?**
Yes — Bauson supports every method exposed by the Bale Bot API, plus ~40 filters, ~50 models, ~10 keyboard builders, and ~20 error types.

**Does Bauson require any dependencies?**
No mandatory third-party dependencies. Python 3.10+ is all you need.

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
