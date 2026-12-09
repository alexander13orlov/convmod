# app_paths.py
# ConvMod: пути к файлам данных (настройки, лог, иконка).
# Файлы лежат рядом с программой: в dev — корень проекта,
# в PyInstaller — папка EXE. Не зависят от текущего каталога запуска.

import sys
from pathlib import Path


def app_dir() -> Path:
    """Каталог программы: папка EXE (PyInstaller) или корень проекта (dev)."""
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent


def settings_path() -> Path:
    return app_dir() / "settings.yaml"


def log_path() -> Path:
    return app_dir() / "modbus_commands.log"


def favicon_path() -> Path:
    return app_dir() / "favicon.ico"
