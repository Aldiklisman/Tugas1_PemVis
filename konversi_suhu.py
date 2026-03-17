# Mohammad Klisman Reynaldy
# F1D022063
# Pemrograman Visual D

import sys
import os
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox


class Converter(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Konversi Suhu")
        self.resize(420, 200)
        self.prompt = QLabel("Masukkan Suhu (Celsius):")
        self.input = QLineEdit()
        self.input.setPlaceholderText("Contoh: 100")
        self.btn_f = QPushButton("Fahrenheit")
        self.btn_k = QPushButton("Kelvin")
        self.btn_r = QPushButton("Reamur")
        self.btn_f.clicked.connect(self.to_fahrenheit)
        self.btn_k.clicked.connect(self.to_kelvin)
        self.btn_r.clicked.connect(self.to_reamur)
        self.result = QLabel("Hasil Konversi:")
        self.result.setObjectName("resultLabel")
        buttons = QHBoxLayout()
        buttons.addWidget(self.btn_f)
        buttons.addWidget(self.btn_k)
        buttons.addWidget(self.btn_r)
        layout = QVBoxLayout()
        layout.addWidget(self.prompt)
        layout.addWidget(self.input)
        layout.addLayout(buttons)
        layout.addWidget(self.result)
        self.setLayout(layout)

    def get_celsius(self):
        s = self.input.text().strip()
        try:
            return float(s)
        except Exception:
            QMessageBox.warning(self, "Validasi", "Masukkan nilai numerik untuk suhu (Celsius).")
            return None

    def to_fahrenheit(self):
        c = self.get_celsius()
        if c is None:
            return
        f = (c * 9/5) + 32
        self.result.setText(f"{c} Celsius = {f:.2f} Fahrenheit")

    def to_kelvin(self):
        c = self.get_celsius()
        if c is None:
            return
        k = c + 273.15
        self.result.setText(f"{c} Celsius = {k:.2f} Kelvin")

    def to_reamur(self):
        c = self.get_celsius()
        if c is None:
            return
        r = c * 4/5
        self.result.setText(f"{c} Celsius = {r:.2f} Reamur")


def main():
    app = QApplication(sys.argv)
    # load optional stylesheet if present
    base = os.path.dirname(__file__)
    path = os.path.join(base, "style.qss")
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                app.setStyleSheet(f.read())
        except Exception:
            pass
    win = Converter()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
