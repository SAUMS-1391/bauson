"""
Bauson is a highly professional async Python bot-building package for Bale, Rubika, and Soroush. It is the simplest package possible, very fast, and the most comprehensive, up-to-date package, fully aligned with the latest official docs.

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
