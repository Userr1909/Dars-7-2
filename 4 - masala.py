# 4-masala. Supermarket savatchasi
# dictda mahsulotlar va narxlari:
# { "Olma": 5000, "Banan": 7000, "Sut": 12000 }
# PyQt5 oynasida foydalanuvchi mahsulotni tanlaydi va miqdorini kiritadi. 
# Natijada savatdagi umumiy summa ko'rsatiladi. Bonus sifatida - umumiy summa 100 mingdan oshsa "Chegirma qo'llandi" xabari chiqsin.
import os
os.system("cls")

from PyQt5.QtWidgets import QApplication, QWidget, QComboBox, QLineEdit, QPushButton, QLabel

class Supermarket(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(500, 300, 400, 250)
        self.mahsulotlar = {
            "Olma": 5000,
            "Banan": 7000,
            "Sut": 12000
        }
    
        self.combo = QComboBox(self)
        self.combo.setGeometry(20, 30, 150, 35)
        self.combo.addItems(self.mahsulotlar.keys())
        
        self.input_miqdor = QLineEdit(self)
        self.input_miqdor.setGeometry(190, 30, 100, 35)
        self.input_miqdor.setPlaceholderText("Miqdori...")
        
        self.btn = QPushButton("Hisoblash", self)
        self.btn.setGeometry(20, 90, 150, 35)
        self.btn.clicked.connect(self.hisobla)
        
        self.label_summa = QLabel("Umumiy summa: 0 so'm", self)
        self.label_summa.setGeometry(20, 140, 300, 30)
        
        self.label_bonus = QLabel("", self)
        self.label_bonus.setGeometry(20, 180, 300, 30)
        
        self.show()
        
    def hisobla(self):
        mahsulot = self.combo.currentText()
        narx = self.mahsulotlar[mahsulot]
        
        miqdor_matn = self.input_miqdor.text()
        if miqdor_matn.isdigit():
            miqdor = int(miqdor_matn)
        else:
            miqdor = 0
            
        umumiy_summa = narx * miqdor
        self.label_summa.setText(f"Umumiy summa: {umumiy_summa} so'm")
        
        if umumiy_summa > 100000:
            self.label_bonus.setText("Chegirma qo'llandi!")
        else:
            self.label_bonus.setText("")

app = QApplication([])
win = Supermarket()
app.exec_()
# tayyor