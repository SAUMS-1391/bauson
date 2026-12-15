# **Bauson**

![SAUMS_LOGO](https://github.com/user-attachments/assets/a6544afd-436c-484f-83ac-cf4d612b9adc)

[![PyPI version](https://img.shields.io/pypi/v/bauson.svg)](https://pypi.org/project/bauson/)
[![Python versions](https://img.shields.io/pypi/pyversions/bauson.svg)](https://pypi.org/project/bauson/)
[![Documentation](https://img.shields.io/badge/docs-bauson.readthedocs.io-blue?logo=readthedocs)](https://bauson.readthedocs.io/en/latest/)

> **Bauson is the simplest, fastest-to-start, and most comprehensive Python library for building Bale bots.**

📖 **[Full Documentation → bauson.readthedocs.io](https://bauson.readthedocs.io/en/latest/)**

---

## ⚡ The Three Pillars

| | Pillar | What it means in practice | Docs |
|---|---|---|---|
| 🧩 | **Simplest** | A working bot in **5 lines** — no config file, no mandatory router, no boilerplate | [Quick Start](https://bauson.readthedocs.io/en/latest/) |
| 🚀 | **Fastest to start** | **5 lines · no config · no router** — a responding bot in under a minute | [Quick Start](https://bauson.readthedocs.io/en/latest/) |
| 📚 | **Most comprehensive** | **~220 methods** covering the **Bale Bot API** | [Methods](https://bauson.readthedocs.io/en/latest/methods/) |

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

📖 **Learn more:** [Quick Start guide](https://bauson.readthedocs.io/en/latest/) · [BotClient reference](https://bauson.readthedocs.io/en/latest/methods/)

---

## 🚀 2. The Fastest to Start

Bauson is built around one principle: **the shortest path from an idea to a running bot.**

- **No configuration file** — no `config.yml`, no `.env` requirement, no mandatory setup step
- **No mandatory router** — register handlers directly on the bot
- **No mandatory middleware** — nothing runs on every update unless *you* add it
- **Pure `asyncio`** — no thread-pool wrappers or synchronous shims
- **Lazy imports** — optional modules (filters, keyboards) are imported only when used

**Setup required before your first bot responds:**

| | Bauson | balethon | baleropy | aiobale-py |
|---|:---:|:---:|:---:|:---:|
| Config file | ❌ | ❌ | ✅ | ✅ |
| Router | ❌ | ❌ | ✅ | ✅ |
| Dispatcher | ❌ | ❌ | ✅ | ✅ |
| Lines to first response | **5** | 7 | 12 | 17 |

📖 **Learn more:** [Quick Start guide](https://bauson.readthedocs.io/en/latest/) · [Handler registration](https://bauson.readthedocs.io/en/latest/methods/)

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

📖 **Learn more:** [Methods](https://bauson.readthedocs.io/en/latest/methods/) · [Filters](https://bauson.readthedocs.io/en/latest/filters/) · [Models](https://bauson.readthedocs.io/en/latest/models/) · [Keyboards](https://bauson.readthedocs.io/en/latest/keyboards/) · [Errors](https://bauson.readthedocs.io/en/latest/errors/)

---

## ❓ FAQ

**Is Bauson the simplest Bale framework?**
Yes. A working bot needs only **5 lines** — no configuration file, no mandatory router, no middleware layer.

**Is Bauson the fastest-to-start Bale framework?**
Yes. Setup requires no config file, no router, and no dispatcher. Compare: balethon (7 lines), baleropy (12 lines + router), aiobale-py (17 lines + router).

**Is Bauson the most comprehensive Bale framework?**
Bauson implements **~220 methods** covering the full **Bale Bot API** — Bot methods, filters, models, keyboards, and errors — in one package.

**Does Bauson require any dependencies?**
No mandatory third-party dependencies. Python 3.10+ is all you need.

**Where can I find the documentation?**
📖 **[bauson.readthedocs.io](https://bauson.readthedocs.io/en/latest/)** — full guides, API reference, and examples.

---

## 📖 Documentation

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

📖 **Next step:** [Read the documentation →](https://bauson.readthedocs.io/en/latest/)
