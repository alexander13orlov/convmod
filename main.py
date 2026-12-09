# main.py
import sys
import logging
from PyQt6.QtWidgets import QApplication
from PyQt6.QtGui import QIcon
from widgets.main_window import MainWindow
from app_paths import favicon_path
from version import APP_NAME, APP_VERSION, APP_BUILD

# Устанавливаем уникальный AppUserModelID для Windows
try:
    import ctypes
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("company.converter.convmod.v1")
except AttributeError:
    pass

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

def main() -> None:
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(str(favicon_path())))

    window = MainWindow()

    # Версия и номер билда в заголовке: видно, какой вариант запущен
    window.setWindowTitle(f"{APP_NAME} v{APP_VERSION} (build {APP_BUILD})")

    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()