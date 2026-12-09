# widgets/byte_field.py (полностью исправленный)
# Python 3.11+, PyQt6

from typing import Optional
from widgets.base_field import NumberField
from widgets.highlighters import ByteHighlighter


class ByteGroupField(NumberField):
    """Поле с подсветкой байтов, без пробелов"""
    
    def __init__(self, label: str, format_type: str, is_long: bool = False, parent: Optional[NumberField] = None) -> None:
        super().__init__(label, format_type, is_long, parent)
        # Подсветчик прикрепляется к документу сразу: подсветка байтов
        # работает при самом первом вводе в поле, а не только после
        # первой дописки конвертера
        self.highlighter: ByteHighlighter = ByteHighlighter(
            self.text_edit.document(), self.format_type)

    
