from PyQt6 import QtWidgets
from PyQt6.QtWidgets import QMainWindow, QLabel, QLineEdit

class MyWindow(QMainWindow):
   def __init__(self):
       super().__init__()
       self.setWindowTitle("My first GUI Application")
       self.setFixedSize(400, 300)

       self.label1 = QLabel("Hello World", self)
       self.label1.move(20, 20)

       self.input1 = QLineEdit(self)
       self.input1.move(20, 50)

       self.button1 = QtWidgets.QPushButton(self)
       self.button1.setText("Click Me")
       self.button1.move(20, 80)
