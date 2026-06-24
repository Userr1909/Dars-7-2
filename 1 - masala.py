# Berilgan masalalarni bajarishda ijodiy fikrlash ko'nikmangizni oshiring.

# 1-masala. Telefon kitobi
# dict ko'rinishida: { "Ali": "99890...", "Vali": "99891..." }.
# PyQt5 oynasida QComboBox orqali ism tanlanadi, tanlangan odamning raqami yonida chiqadi.
import os
os.system("cls")

from PyQt5.QtWidgets import QApplication, QWidget, QComboBox, QLabel
from PyQt5.QtCore import Qt

class TelefonKitobi(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(500, 300, 400, 200)
        self.kontaktlar = {
            "Ali": "+998 91 234 57 67",
            "Vali": "+998 91 987 65 43",
            "Qosim": "+998 90 387 45 45",
            "Bobur": "+998 95 887 15 73",
            "Karim": "+998 97 187 55 23"
        }
        
        self.combo = QComboBox(self)
        self.combo.setGeometry(20, 50, 150, 40)
        self.combo.addItems(self.kontaktlar.keys())
        
        self.label = QLabel(self)
        self.label.setGeometry(200, 50, 150, 40)
        
        self.combo.currentTextChanged.connect(self.korsat)
        
        self.korsat(self.combo.currentText())
        self.show()
        
    def korsat(self, ism):
        raqam = self.kontaktlar[ism]
        self.label.setText(raqam)

app = QApplication([])
win = TelefonKitobi()
app.exec_()
# tayyor