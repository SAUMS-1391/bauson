# 02. Installation and Imports

This lesson installs Bauson and explains how to import the client for the platform you are targeting.

## Requirements

### Python environment

Use a supported Python environment for your project and keep its dependencies isolated in a virtual environment.

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\activate
```

On macOS and Linux:

```bash
source .venv/bin/activate
```

### Install Bauson

Install the package from PyPI:

```bash
python -m pip install --upgrade bauson
```

To check that Python can import the package:

```bash
python -c "import bauson; print(bauson.__version__)"
```

The package source defines `__version__`; the printed value reflects the version installed in your environment.

## Import the Correct Platform Package

Bauson keeps each messenger client in its own namespace. Import from the platform you intend to use.

### Bale

```python
from bauson.bale import BotClient, filters, models, keyboards, enums
```

### Rubika

```python
from bauson.rubika import BotClient, filters, models, keyboards, enums
```

### Soroush Plus

```python
from bauson.soroush import BotClient, filters, models, keyboards, enums
```

You do not import a universal `BotClient` directly from the root `bauson` package. Select the platform namespace explicitly.

## A Minimal Import Test

Create a file named `check_bauson.py`:

```python
from bauson.bale import BotClient, filters

print("Bauson imports successfully.")
```

Run it:

```bash
python check_bauson.py
```

The example uses Bale only to demonstrate the import path. Replace `bauson.bale` with `bauson.rubika` or `bauson.soroush` for another platform.

## Keep Your Token Out of Source Code

### Do not commit real tokens

A bot token grants access to the bot. Treat it as a secret.

For a local experiment, a placeholder is enough to understand the examples:

```python
TOKEN = "YOUR_BOT_TOKEN"
```

For a real project, load the token from an environment variable:

```python
import os

TOKEN = os.environ["BALE_BOT_TOKEN"]
```

Set the corresponding environment variable before running the program. Use a platform-specific variable name so that the selected token is clear.

## Optional Webhook Dependencies

Polling does not require the webhook server dependencies.

The current webhook implementation imports **FastAPI** and **Uvicorn** when webhook mode starts. Install them in your environment when you plan to use webhooks:

```bash
python -m pip install fastapi uvicorn
```

## Common Installation Problems

### `ModuleNotFoundError: No module named 'bauson'`

Check that:

- The virtual environment is active.
- Bauson was installed into the same Python interpreter that runs your file.
- You used `python -m pip` with the interpreter you intend to use.

### Importing the wrong client

Use `bauson.bale`, `bauson.rubika`, or `bauson.soroush`. The namespace determines which platform API implementation is loaded.

## Next Step

Continue to [Your First Bot](03-your-first-bot.md) and create a client that responds to incoming updates.
