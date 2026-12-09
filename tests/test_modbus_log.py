# tests/test_modbus_log.py
# project_root/tests/test_modbus_log.py
# Python 3.11+, PyQt6
# Лог Modbus: по мере ввода символы в лог не пишутся (раньше каждая
# клавиша добавляла запись в modbus_commands.log); запись — только по Enter.

import os
import sys
import tempfile
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtTest import QTest
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication


class TestModbusLogOnEnter(unittest.TestCase):
    """Запись в лог — только по Enter, а не на каждый символ."""

    qapp: "QApplication"
    tmp: "tempfile.NamedTemporaryFile"

    @classmethod
    def setUpClass(cls) -> None:
        cls.qapp = QApplication.instance() or QApplication(sys.argv)

    def setUp(self) -> None:
        from widgets.modbus_widget import ModbusWidget
        from widgets.log_widget import LogWidget
        self.tmp = tempfile.NamedTemporaryFile(
            mode="w", suffix=".log", delete=False, encoding="utf-8")
        self.tmp.close()
        os.remove(self.tmp.name)  # лог появляется только при записи

        self.log = LogWidget()
        self.log.log_file = self.tmp.name  # не трогаем общий лог проекта
        self.log.log_text.clear()

        self.w = ModbusWidget()
        self.w.set_log_widget(self.log)

    def tearDown(self) -> None:
        self.w.deleteLater()
        self.log.deleteLater()
        try:
            if os.path.exists(self.tmp.name):
                os.remove(self.tmp.name)
        finally:
            pass

    def test_typing_does_not_write_log(self) -> None:
        # Посимвольный ввод: текст меняется трижды — записей быть не должно
        self.w.input_edit.setText("1")
        self.w.input_edit.setText("11")
        self.w.input_edit.setText("1103")
        self.qapp.processEvents()
        self.assertEqual(self.log.log_text.toPlainText(), "")
        self.assertFalse(os.path.exists(self.tmp.name))

    def test_enter_writes_single_log_entry(self) -> None:
        frame = "1103006B00037687"
        self.w.input_edit.setText(frame)
        self.qapp.processEvents()
        # Enter — как у пользователя
        QTest.keyClick(self.w.input_edit, Qt.Key.Key_Return)
        self.qapp.processEvents()

        content = self.log.log_text.toPlainText()
        self.assertIn(frame, content)
        # ровно одна запись
        self.assertEqual(len([ln for ln in content.splitlines() if ln.strip()]), 1)

        with open(self.tmp.name, encoding="utf-8") as f:
            file_lines = [ln for ln in f.read().splitlines() if ln.strip()]
        self.assertEqual(len(file_lines), 1)
        self.assertIn(frame, file_lines[0])

    def test_enter_on_empty_field_writes_nothing(self) -> None:
        self.w.input_edit.clear()
        QTest.keyClick(self.w.input_edit, Qt.Key.Key_Return)
        self.qapp.processEvents()
        self.assertEqual(self.log.log_text.toPlainText(), "")


if __name__ == "__main__":
    unittest.main()
