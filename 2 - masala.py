# 2-masala. Oyma-oy byudjet nazorati
# Har bir oy uchun xarajatlar ro'yxati dictda saqlanadi:
# {"Yanvar": [1200000, 500000], "Fevral": [2000000, 800000]}
# Foydalanuvchi oynada oy nomini tanlasa, shu oyning umumiy xarajati hisoblab chiqarilsin.
import os
os.system("cls")

from PyQt5.QtWidgets import QApplication, QWidget, QComboBox, QLabel

class ByudjetNazorati(QWidget):
    def __init__(self):
        super().__init__()
        self.setGeometry(500, 300, 400, 200)
        
        self.byudjet = {
            "Yanvar": [1200000, 500000],
            "Fevral": [2000000, 800000]
        }
        
        self.combo = QComboBox(self)
        self.combo.setGeometry(20, 50, 150, 40)
        self.combo.addItems(self.byudjet.keys())
        
        self.label = QLabel(self)
        self.label.setGeometry(200, 50, 180, 40)
        
        self.combo.currentTextChanged.connect(self.hisobla)
        self.hisobla(self.combo.currentText())
        self.show()
        
    def hisobla(self, oy_nomi):
        xarajatlar = self.byudjet[oy_nomi]
        jami = sum(xarajatlar)
        self.label.setText(f"Jami: {jami} so'm")

app = QApplication([])
win = ByudjetNazorati()
app.exec_()
# tayyor