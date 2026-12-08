"""Запуск бота: python run.py"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "_core"))
sys.path.insert(0, str(HERE))
import runner  # noqa: E402
import bot  # noqa: E402

runner.start("control", "CONTROL_TOKEN", bot.build, getattr(bot, "on_start", None))
