# 3-masala. Ofis xodimlari
# dictda xodimlarning ismi va lavozimi saqlanadi:
# { "Dilshod": "Direktor", "Aziza": "Hisobchi" }
# PyQt5 oynasida ism LineEdit orqli ism kiritiladi, sizning vazifangiz xodimning lavozimini ko'rsatish. 
# Qo'shimcha qilib, yangi xodim qo'shish imkoniyatini ham qo'shing
import os
os.system("cls")

from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit, QPushButton, QLabel

class OfisXodimlari(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(500, 300, 450, 250)
        self.xodimlar = {
            "Dilshod": "Direktor",
            "Aziza": "Hisobchi"
        }
        
        self.input_qidiruv = QLineEdit(self)
        self.input_qidiruv.setGeometry(20, 30, 160, 35)
        self.input_qidiruv.setPlaceholderText("Ism kiriting...")
        
        self.btn_qidiruv = QPushButton("Lavozimni ko'rish", self)
        self.btn_qidiruv.setGeometry(190, 30, 130, 35)
        
        self.label_natija = QLabel("Lavozim: ", self)
        self.label_natija.setGeometry(20, 80, 300, 35)
        
        self.btn_qidiruv.clicked.connect(self.lavozimni_top)
        
        self.input_ism = QLineEdit(self)
        self.input_ism.setGeometry(20, 140, 130, 35)
        self.input_ism.setPlaceholderText("Yangi ism...")
        
        self.input_lavozim = QLineEdit(self)
        self.input_lavozim.setGeometry(160, 140, 130, 35)
        self.input_lavozim.setPlaceholderText("Lavozimi...")
        
        self.btn_qoshish = QPushButton("Qo'shish", self)
        self.btn_qoshish.setGeometry(300, 140, 100, 35)
        
        self.btn_qoshish.clicked.connect(self.xodim_qosh)
        
        self.show()
        
    def lavozimni_top(self):
        ism = self.input_qidiruv.text()
        if ism in self.xodimlar:
            self.label_natija.setText(f"Lavozim: {self.xodimlar[ism]}")
        else:
            self.label_natija.setText("Xodim topilmadi!")
            
    def xodim_qosh(self):
        yangi_ism = self.input_ism.text()
        yangi_lavozim = self.input_lavozim.text()
        
        if yangi_ism and yangi_lavozim:
            self.xodimlar[yangi_ism] = yangi_lavozim
            self.label_natija.setText(f"{yangi_ism} muvaffaqiyatli qo'shildi!")
            self.input_ism.clear()
            self.input_lavozim.clear()

app = QApplication([])
win = OfisXodimlari()
app.exec_()
# tayyor