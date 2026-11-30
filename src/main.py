import platform
import sys

from PyQt6.QtWidgets import QApplication

import settings
from interface import MainWindow

def main():
    settings.CURENT_OS = platform.system()

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
