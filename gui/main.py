import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget, QTextEdit, QPushButton

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("LLM GUI - Fase 1")
        self.setGeometry(100, 100, 600, 400)

        # Chatveld
        self.chat_display = QTextEdit()
        self.chat_display.setReadOnly(True)

        # Knop om model te laden
        self.load_button = QPushButton("Laad Model")
        self.load_button.clicked.connect(self.load_model)

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.chat_display)
        layout.addWidget(self.load_button)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def load_model(self):
        self.chat_display.append("Model wordt geladen...")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
