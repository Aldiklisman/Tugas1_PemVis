#Mohammad Klisman Reynaldy
#F1D022063   
#Pemrograman Visual D

import sys
import os
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QMessageBox,
)


def load_stylesheet(app: QApplication) -> None:
    base = os.path.dirname(__file__)
    path = os.path.join(base, "style.qss")
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                app.setStyleSheet(f.read())
        except Exception:
            pass


class BiodataForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Form Biodata Mahasiswa")
        self.resize(480, 360)

        self.name_label = QLabel("Nama Lengkap:")
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Masukkan nama lengkap")

        self.nim_label = QLabel("NIM:")
        self.nim_input = QLineEdit()
        self.nim_input.setPlaceholderText("Masukkan NIM")

        self.kelas_label = QLabel("Kelas:")
        self.kelas_input = QLineEdit()
        self.kelas_input.setPlaceholderText("Contoh: TI-2A")

        self.gender_label = QLabel("Jenis Kelamin:")
        self.gender_combo = QComboBox()
        self.gender_combo.addItem("-- Pilih Jenis Kelamin --")
        self.gender_combo.addItem("Laki-laki")
        self.gender_combo.addItem("Perempuan")

        self.show_button = QPushButton("Tampilkan")
        self.show_button.clicked.connect(self.on_show)

        self.reset_button = QPushButton("Reset")
        self.reset_button.clicked.connect(self.on_reset)

        self.result_label = QLabel("DATA BIODATA\n\nNama: \nNIM: \nKelas: \nJenis Kelamin: ")
        self.result_label.setObjectName("resultLabel")

        form_layout = QVBoxLayout()

        row_name = QHBoxLayout()
        row_name.addWidget(self.name_label)
        row_name.addWidget(self.name_input)
        form_layout.addLayout(row_name)

        row_nim = QHBoxLayout()
        row_nim.addWidget(self.nim_label)
        row_nim.addWidget(self.nim_input)
        form_layout.addLayout(row_nim)

        row_kelas = QHBoxLayout()
        row_kelas.addWidget(self.kelas_label)
        row_kelas.addWidget(self.kelas_input)
        form_layout.addLayout(row_kelas)

        row_gender = QHBoxLayout()
        row_gender.addWidget(self.gender_label)
        row_gender.addWidget(self.gender_combo)
        form_layout.addLayout(row_gender)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.show_button)
        btn_layout.addWidget(self.reset_button)
        form_layout.addLayout(btn_layout)

        form_layout.addWidget(self.result_label)

        self.setLayout(form_layout)

    def validate(self) -> bool:
        """Check that all fields are filled. Return True if valid, else show message and return False."""
        name = self.name_input.text().strip()
        nim = self.nim_input.text().strip()
        kelas = self.kelas_input.text().strip()
        gender_index = self.gender_combo.currentIndex()

        if not name:
            QMessageBox.warning(self, "Validasi", "Field Nama belum diisi.")
            return False
        if not nim:
            QMessageBox.warning(self, "Validasi", "Field NIM belum diisi.")
            return False
        if not kelas:
            QMessageBox.warning(self, "Validasi", "Field Kelas belum diisi.")
            return False
        # gender_index 0 is placeholder
        if gender_index == 0:
            QMessageBox.warning(self, "Validasi", "Pilih Jenis Kelamin.")
            return False
        return True

    def on_show(self):
        if not self.validate():
            return
        name = self.name_input.text().strip()
        nim = self.nim_input.text().strip()
        kelas = self.kelas_input.text().strip()
        gender = self.gender_combo.currentText()

        text = (
            "DATA BIODATA\n\n"
            f"Nama: {name}\n"
            f"NIM: {nim}\n"
            f"Kelas: {kelas}\n"
            f"Jenis Kelamin: {gender}"
        )
        self.result_label.setText(text)

    def on_reset(self):
        self.name_input.clear()
        self.nim_input.clear()
        self.kelas_input.clear()
        self.gender_combo.setCurrentIndex(0)

        self.result_label.setText("DATA BIODATA\n\nNama: \nNIM: \nKelas: \nJenis Kelamin: ")


def main():
    app = QApplication(sys.argv)
    load_stylesheet(app)
    win = BiodataForm()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
