# tests/test_byte_highlight_first_input.py
# project_root/tests/test_byte_highlight_first_input.py
# Python 3.11+, PyQt6
# Регрессия: подсветка байтов работает при самом первом вводе в поле
# после запуска (подсветчик создаётся в ByteGroupField.__init__,
# а не после первой дописки конвертера).

import os
import sys
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QTextCursor

from widgets.byte_field import ByteGroupField


class TestByteHighlightFirstInput(unittest.TestCase):
    """Подсветчик прикреплён к документу с момента создания поля."""

    qapp: "QApplication"

    @classmethod
    def setUpClass(cls) -> None:
        cls.qapp = QApplication.instance() or QApplication(sys.argv)

    def test_highlighter_exists_before_any_value(self) -> None:
        field = ByteGroupField("HEX прямой код:", "hex_direct", is_long=True)
        try:
            self.assertIsNotNone(field.highlighter)
            self.assertIs(field.highlighter.document(), field.text_edit.document())
        finally:
            field.deleteLater()

    def test_first_user_input_is_highlighted(self) -> None:
        field = ByteGroupField("HEX прямой код:", "hex_direct", is_long=True)
        try:
            # Прямой пользовательский ввод (без set_value_silent)
            field.text_edit.setPlainText("1F2A")
            # Дождёмся переподсветки документа (QSyntaxHighlighter работает
            # через внутренний таймер) — предохранитель от зависания,
            # на порядок больше типового времени переподсветки
            QTest.qWait(100)
            doc = field.text_edit.document()
            cur0 = QTextCursor(doc)
            cur0.setPosition(0)   # первый байт: «1F»
            color_byte0 = cur0.charFormat().background().color()
            cur1 = QTextCursor(doc)
            cur1.setPosition(2)   # второй байт: «2A»
            color_byte1 = cur1.charFormat().background().color()
            self.assertTrue(color_byte0.isValid())
            self.assertTrue(color_byte1.isValid())
            self.assertNotEqual(color_byte0, color_byte1)
        finally:
            field.deleteLater()


if __name__ == "__main__":
    unittest.main()