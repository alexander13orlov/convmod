# tests/test_config_manager.py
# project_root/tests/test_config_manager.py
# Python 3.11+, PyQt6

import os
import tempfile
import unittest

import yaml

from config_manager import ConfigManager


class TestConfigManager(unittest.TestCase):
    """Регрессия: load() не должен мутировать default_config."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _manager_with_file(self) -> tuple:
        """ConfigManager, читающий файл в temp-каталоге (не зависит от CWD)."""
        manager = ConfigManager()
        path = os.path.join(self._tmp.name, "settings.yaml")
        manager.config_file = path
        return manager, path

    def _write_config(self, path: str, config: dict) -> None:
        with open(path, "w", encoding="utf-8") as f:
            yaml.safe_dump(config, f, allow_unicode=True)

    def test_defaults_not_mutated_after_load(self) -> None:
        manager, path = self._manager_with_file()
        self._write_config(path, {"modbus": {"protocol": "ASCII"}})
        first = manager.load()
        self.assertEqual(first["modbus"]["protocol"], "ASCII")

        # Удаляем файл: повторная load() должна вернуть исходные дефолты,
        # а не накопленные значения из первой загрузки
        os.remove(path)
        second = manager.load()
        self.assertEqual(second["modbus"]["protocol"], "TCP")

    def test_load_missing_file_returns_defaults(self) -> None:
        manager, _ = self._manager_with_file()
        config = manager.load()
        self.assertEqual(config["modbus"]["protocol"], "TCP")
        self.assertTrue(config["converter"]["visible_fields"]["decimal"])


if __name__ == "__main__":
    unittest.main()
