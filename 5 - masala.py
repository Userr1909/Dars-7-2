# 5-masala. Dars jadvali
# dictda dars jadvali saqlansin saqlansin:
# {"Dushanba": ["Matematika", "Fizika"], "Seshanba": ["Ingliz tili", "Tarix"]}
# Foydalanuvchi kun tanlasa, shu kunga oid darslar ro'yxati chiqsin.
import os
os.system("cls")

from PyQt5.QtWidgets import QApplication, QWidget, QComboBox, QLabel

class DarsJadvali(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(500, 300, 430, 200)
        self.setWindowTitle("Dars Jadvali")
        self.jadval = {
            "Dushanba": ["Matematika", "Fizika"],
            "Seshanba": ["Ingliz tili", "Tarix"],
            "Chorshanba": ["Ona tili", "Informatika"]
        }
        
        self.combo = QComboBox(self)
        self.combo.setGeometry(20, 50, 150, 40)
        self.combo.addItems(self.jadval.keys())
        
        self.label_darslar = QLabel(self)
        self.label_darslar.setGeometry(190, 50, 230, 40)
        
        self.combo.currentTextChanged.connect(self.darslarni_korsat)
        
        self.darslarni_korsat(self.combo.currentText())
        self.show()
        
    def darslarni_korsat(self, kun):
        fanlar_royxati = self.jadval[kun]
        matn = ", ".join(fanlar_royxati)
        self.label_darslar.setText(f"Darslar: {matn}")

app = QApplication([])
win = DarsJadvali()
app.exec_()
# tayyor