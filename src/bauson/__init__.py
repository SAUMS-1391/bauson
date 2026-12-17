"""
Async-first Python framework for Bale messenger bots — 220+ API methods, built-in rate limiting, per-user queues, FSM/state management, composable filters, and sync support.

|||||  |||||| ||  ||  ||||| |||||| ||  ||
||  || ||  || ||  || ||     ||  || ||| ||
|||||  |||||| ||  ||  ||||  ||  || ||||||
||  || ||  || ||  ||     || ||  || || |||
|||||  ||  || |||||| |||||  |||||| ||  ||


Documents: https://bauson.readthedocs.io

Official Channel: https://ble.ir/saums_channel
Github: https://Github.com/saums-1391/bauson
Pypi: https://pypi.org/project/bauson
Payagit: https://payagit.pn-src.ir/saums-1391/bauson
"""

from .bot import BotClient
from .filters import filters

__all__ = ["BotClient", "filters"]

__version__ = '1.13.0'
