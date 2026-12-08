"""Запуск бота: python run.py"""
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "_core"))
sys.path.insert(0, str(HERE))

import runner  # noqa: E402
import bot  # noqa: E402


class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, format, *args):
        pass


def keep_port_open():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()


threading.Thread(target=keep_port_open, daemon=True).start()

runner.start("control", "CONTROL_TOKEN", bot.build, getattr(bot, "on_start", None))
