# _tmp_debug_highlight.py — временный скрипт диагностики подсветки (удалить после)
import os
import sys

os.environ["QT_QPA_PLATFORM"] = "offscreen"

from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtTest import QTest
from PyQt6.QtGui import QTextCursor
from widgets.byte_field import ByteGroupField

app = QApplication(sys.argv)
field = ByteGroupField("HEX:", "hex_direct", is_long=True)
win = QMainWindow()
win.setCentralWidget(field)
win.show()
QTest.qWait(50)
field.text_edit.setPlainText("1F2A")
QTest.qWait(200)
doc = field.text_edit.document()
block = doc.findBlockByNumber(0)
print("A frag bg:", block.begin().fragment().format().background().style(),
      block.begin().fragment().format().background().color().name())
field.highlighter.highlightBlock(block.text())
QTest.qWait(100)
print("B after manual highlightBlock:",
      block.begin().fragment().format().background().style(),
      block.begin().fragment().format().background().color().name())
c = QTextCursor(doc)
c.setPosition(2)
print("C pos2:", c.charFormat().background().style(),
      c.charFormat().background().color().name())