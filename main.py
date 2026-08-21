import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QApplication, QFrame, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton


def display_horizontal_layout():
    horizontal_layout = QHBoxLayout()
    horizontal_layout.setContentsMargins(15, 15, 15, 15)
    horizontal_layout.setSpacing(15)
    return horizontal_layout

def create_calculator_button(text,call_back_handler):
    button = QPushButton(text)
    button.setStyleSheet("""
    QPushButton {
        color:black;
        text-align:center;
        padding:10px 10px;
        border-radius:10px;
        background-color:#fffafa;
        border: none;
    }
    
    QPushButton:hover {
        background-color:#eee9e9;
    }
    
    QPushButton:pressed {
        background-color:#cdc9c9;
    }
    """)
    button.clicked.connect(lambda:call_back_handler(text))
    return button

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Calculator")
        self.resize(400,480)
        self.setupUi()

    def setupUi(self):
        self.main_app_page = QFrame()
        self.setCentralWidget(self.main_app_page)
        self.main_app_page.setStyleSheet("background-color:#9fb6cd;")

        self.main_layout = QVBoxLayout()
        self.main_app_page.setLayout(self.main_layout)
        self.main_layout.setContentsMargins(15,15,15,15)
        self.main_layout.setSpacing(15)

        create_screen_layout = display_horizontal_layout()
        self.display_screen = QLineEdit()
        self.display_screen.setStyleSheet("""
        QLineEdit {
            background-color:#fffafa;
            border-radius:10px;
            border:1px solid #708090;
            padding:5px 5px;
            font-size:14px;
        }
        
        QLineEdit:focus{
            background-color:#eee9e9;
        }
                                          """)
        self.display_screen.setFixedWidth(380)
        self.display_screen.setFixedHeight(40)
        self.display_screen.setAlignment(Qt.AlignmentFlag.AlignCenter)

        create_screen_layout.addStretch()
        create_screen_layout.addWidget(self.display_screen)
        create_screen_layout.addStretch()
        self.main_layout.addLayout(create_screen_layout)

        button_row_one = display_horizontal_layout()
        button_row_two = display_horizontal_layout()
        button_row_three = display_horizontal_layout()
        button_row_four = display_horizontal_layout()

        for index,each_number in enumerate([7,8,9,"÷",4,5,6,"x",1,2,3,"-",0,".","=","+"]):
            calculator_button = create_calculator_button(str(each_number),self.handle_calculator_button_clicked)
            if index <= 3:
                button_row_one.addWidget(calculator_button)
            if 3 < index <= 7:
                button_row_two.addWidget(calculator_button)
            if 7 < index <= 11:
                button_row_three.addWidget(calculator_button)
            if 11 < index <= 15:
                button_row_four.addWidget(calculator_button)

        self.main_layout.addLayout(button_row_one)
        self.main_layout.addLayout(button_row_two)
        self.main_layout.addLayout(button_row_three)
        self.main_layout.addLayout(button_row_four)

    def handle_calculator_button_clicked(self, charactor):
        pass



app = QApplication(sys.argv)

window = MainWindow()
window.show()
sys.exit(app.exec())

"""
class Calculator:

    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def validation(self):
        if str(self.num1).isnumeric() and str(self.num2).isnumeric():
            self.num1 = int(self.num1)
            self.num2 = int(self.num2)
            return True
        else:
            return False

    def plus(self):
        if self.validation():
            return self.num1 + self.num2
        return "input error, please enter a number"


    def minus(self):
        if self.validation():
            return self.num1 - self.num2
        return "input error, please enter a number"

    def multiply(self):
        if self.validation():
            return self.num1 * self.num2
        return "input error, please enter a number"

    def divide(self):
        if self.validation():
            return self.num1 / self.num2
        return "input error, please enter a number"

calculator = Calculator('pp',4)
print(calculator.plus())


def calculation(num1, num2, operation):
    num1 = int(num1)
    num2 = int(num2)
    if str(num1).isnumeric() and str(num2).isnumeric():
        if operation == '+':
            return num1 + num2
        if operation == '-':
            return num1 - num2
        if operation == '*':
            return num1 * num2
        if operation == '/':
            return num1 / num2
        return "input error, please enter correct operator"
    else:
        return "input error, please enter a number"

num1 = ('5')
num2 = (2)
operation = ('*')
print(calculation(num1, num2, operation))
"""