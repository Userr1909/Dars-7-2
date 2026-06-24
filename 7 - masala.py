# 7-masala. Kutubxona katalogi 
# Kutubxona kitoblari listda saqlangan:
# ["Python Asoslari", "Flask Dasturlash", "Sun'iy Intellekt"]
# Qidiruv oynasiga matn yozilsa, mos kelgan kitoblar ro'yxatda chiqadi. Masalan: "Py" yozsa -> "Python Asoslari" chiqadi. 
import os
os.system("cls")

from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QLabel

class Kutubxona(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(500, 300, 400, 250)
        self.setWindowTitle("Kutubxona Katalogi")
        self.kitoblar = ["Python Asoslari", "Flask Dasturlash", "Sun'iy Intellekt"]
        
        self.input_qidiruv = QLineEdit(self)
        self.input_qidiruv.setGeometry(20, 30, 250, 35)
        self.input_qidiruv.setPlaceholderText("Kitob nomini yozing...")
        
        self.input_qidiruv.textChanged.connect(self.qidiruv)
        
        self.label_natija = QLabel("Barcha kitoblar:\n" + "\n".join(self.kitoblar), self)
        self.label_natija.setGeometry(20, 80, 350, 140)
        self.label_natija.setStyleSheet("font-size: 14px;")
        
        self.show()
        
    def qidiruv(self, matn):
        if not matn:
            self.label_natija.setText("Barcha kitoblar:\n" + "\n".join(self.kitoblar))
            return
        mos_kitoblar = []
        for kitob in self.kitoblar:
            if matn.lower() in kitob.lower():
                mos_kitoblar.append(kitob)
        if mos_kitoblar:
            self.label_natija.setText("Topilgan kitoblar:\n" + "\n".join(mos_kitoblar))
        else:
            self.label_natija.setText("Hech qanday kitob topilmadi.")

app = QApplication([])
win = Kutubxona()
app.exec_()
# tayyor