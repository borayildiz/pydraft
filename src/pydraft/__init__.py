import sys

from PySide6.QtWidgets import QApplication, QLabel, QMainWindow


def main() -> None:
    app = QApplication(sys.argv)
    window = QMainWindow()
    window.setWindowTitle("pydraft")
    window.setCentralWidget(QLabel("Hello from PySide6"))
    window.resize(320, 120)
    window.show()
    sys.exit(app.exec())
