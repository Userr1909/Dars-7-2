# 6-masala. To'plamdan tasodifiy tanlash
# listda talabalar ismlari saqlansin.
# Foydalanuvchi 'Tanlash' tugmasini bossa, dastur random.choice() yordamida bitta ismni chiqaradi.
import os
os.system("cls")

import random
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel

class TasodifiyTanlov(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(500, 300, 400, 200)
        self.setWindowTitle("Tasodifiy Talaba")
        self.talabalar = ["Ali", "Vali", "Sardor", "Aziza", "Olim"]
        
        self.btn = QPushButton("Tanlash", self)
        self.btn.setGeometry(40, 60, 120, 40)
        self.btn.clicked.connect(self.tanla)
        
        self.label_ism = QLabel("Talaba ismi...", self)
        self.label_ism.setGeometry(190, 60, 180, 40)
        self.show()
        
    def tanla(self):
        tasodifiy_ism = random.choice(self.talabalar)
        self.label_ism.setText(tasodifiy_ism)

app = QApplication([])
win = TasodifiyTanlov()
app.exec_()
# tayyor