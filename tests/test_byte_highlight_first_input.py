# tests/test_byte_highlight_first_input.py
# project_root/tests/test_byte_highlight_first_input.py
# Python 3.11+, PyQt6
# Регрессия: подсветка байтов работает при самом первом вводе в поле
# после запуска (подсветчик создаётся в ByteGroupField.__init__,
# а не после первой дописки конвертера).
#
# Важно: в Qt 6.8 форматы QSyntaxHighlighter НЕ записываются в QTextDocument
# (см. документацию QSyntaxHighlighter::setFormat) — они хранятся в
# QTextLayout блока и накладываются при рендере. Поэтому тест читает
# document().findBlockByNumber(0).layout().formats(), а не
# QTextCursor.charFormat() (в документе форматов нет по определению).

import os
import sys
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtTest import QTest
from PyQt6.QtWidgets import QApplication, QMainWindow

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
        win = QMainWindow()
        win.setCentralWidget(field)
        win.show()
        try:
            # Прямой пользовательский ввод (без set_value_silent)
            field.text_edit.setPlainText("1F2A")
            # Дождёмся переподсветки (QSyntaxHighlighter срабатывает на
            # изменение документа) — предохранитель от зависания, на порядок
            # больше типового времени переподсветки
            QTest.qWait(100)
            doc = field.text_edit.document()
            layout = doc.findBlockByNumber(0).layout()
            self.assertIsNotNone(layout)
            ranges = layout.formats()
            self.assertEqual(len(ranges), 2)
            # Байт «1F» (позиции 0-1) и байт «2A» (позиции 2-3)
            self.assertEqual((ranges[0].start, ranges[0].length), (0, 2))
            self.assertEqual((ranges[1].start, ranges[1].length), (2, 2))
            color0 = ranges[0].format.background().color()
            color1 = ranges[1].format.background().color()
            self.assertTrue(color0.isValid())
            self.assertTrue(color1.isValid())
            self.assertNotEqual(color0, color1)
        finally:
            win.close()
            field.deleteLater()


if __name__ == "__main__":
    unittest.main()