# PYTHONG BASIC 2 NUMBER CALCULATOR
# USING PYQT6 FOR THE GUI.
# CREATED BY JOHAN SCHEEPERS.

import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QLabel, QLineEdit, QHBoxLayout

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.userValues = []
        self.userOperator = []
        self.unumber = ""

        self.setWindowTitle("Python Calculator")

        mainwindow = QWidget()
        self.setCentralWidget(mainwindow)

        self.lable = QLabel("Enter Calculation:")
        self.userInputField = QLabel(f"{self.unumber}")

        self.add = QPushButton("+")
        self.sub = QPushButton("-")
        self.div = QPushButton("/")
        self.multi = QPushButton("*")
        self.deci = QPushButton(".")
        self.clearAll = QPushButton("C/A")
        self.clear = QPushButton("C")

        self.one = QPushButton("1")
        self.two = QPushButton("2")
        self.three = QPushButton("3")
        self.four = QPushButton("4")
        self.five = QPushButton("5")
        self.six = QPushButton("6")
        self.seven = QPushButton("7")
        self.eight = QPushButton("8")
        self.nine = QPushButton("9")
        self.zero = QPushButton("0")

        self.calculate = QPushButton("=")

        self.calculate.clicked.connect(self.on_submit)
        self.add.clicked.connect(lambda:self.userInput("+"))
        self.sub.clicked.connect(lambda:self.userInput("-"))
        self.multi.clicked.connect(lambda:self.userInput("*"))
        self.div.clicked.connect(lambda:self.userInput("/"))

        self.one.clicked.connect(lambda:self.userNumber("1"))
        self.two.clicked.connect(lambda:self.userNumber("2"))
        self.three.clicked.connect(lambda:self.userNumber("3"))
        self.four.clicked.connect(lambda:self.userNumber("4"))
        self.five.clicked.connect(lambda:self.userNumber("5"))
        self.six.clicked.connect(lambda:self.userNumber("6"))
        self.seven.clicked.connect(lambda:self.userNumber("7"))
        self.eight.clicked.connect(lambda:self.userNumber("8"))
        self.nine.clicked.connect(lambda:self.userNumber("9"))
        self.zero.clicked.connect(lambda:self.userNumber("0"))
        self.deci.clicked.connect(lambda:self.userNumber("."))

        # Parent Layout
        layout = QVBoxLayout()
        layout.addWidget(self.lable)
        layout.addWidget(self.userInputField)

        # Horizontal Child layout - layout of buttons: clear all, clear, division, multiplication.
        row1 = QHBoxLayout()
        # Clear all - used to clear entire user value array. STILL NEEDS TO BE IMPLEMENTATION!
        row1.addWidget(self.clearAll)
        # Clear - used to clear current input field that hasn't been added to user value array. STILL NEEDS TO BE IMPLEMENTATION!
        row1.addWidget(self.clear)
        # Division - dived number 1 with number 2
        row1.addWidget(self.div)
        # Multiplication - multiplies number 1 with number 2
        row1.addWidget(self.multi)

        # Horizontal Child Layout - Layout for buttons: 7, 8, 9, subtraction(-).
        row2 = QHBoxLayout()
        # Button for number 7.
        row2.addWidget(self.seven)
        # Button for number 8.
        row2.addWidget(self.eight)
        # Button for number 9
        row2.addWidget(self.nine)
        # Button for subtraction(-), subtracts number 2 from number 1.
        row2.addWidget(self.sub)

        # Horizontal Child Layout - Layout is used for buttons: 4, 5, 6, Addition(+).
        row3 = QHBoxLayout()
        # Button for number 4.
        row3.addWidget(self.four)
        # Button for number 5.
        row3.addWidget(self.five)
        # Button for number 6.
        row3.addWidget(self.six)
        # Button for Addition(+).
        row3.addWidget(self.add)

        # Horizontal Child Layout - Layout is used for buttons: 1, 2, 3, calculate(=).
        row4 = QHBoxLayout()
        # Button for number 1.
        row4.addWidget(self.one)
        # Button for number 2.
        row4.addWidget(self.two)
        # Button for number 3.
        row4.addWidget(self.three)
        # Button for calculation of number 1 and numbmer 2 depending on the chosen operator.
        row4.addWidget(self.calculate)

        # Horizontal Child layout - layout for buttons: 0, decimal(.)
        row5 = QHBoxLayout()
        # Button for 0.
        row5.addWidget(self.zero)
        # Button for decimal(.), this allows the user to enter a float point number.
        row5.addWidget(self.deci)

        # Adds all child layouts(row1, row2, row3, row4, row5) to Parent layout(layout).
        layout.addLayout(row1)
        layout.addLayout(row2)
        layout.addLayout(row3)
        layout.addLayout(row4)
        layout.addLayout(row5)

        # Sets the layout that should be used by the mainWindow.
        mainwindow.setLayout(layout)

    # Function userNumber takes each number button press and adds it to a string self.unumber.
    def userNumber(self, number):
        self.unumber = self.unumber + number
        self.userInputField.setText(f"{self.unumber}")

    # Function that takes the operator the user wants to use and appends it to the self.userOperator array.
    # This function also adds the complete self.unumber string to the self.userValues array.
    # It then clears the self.unumber variable with an empty string, which then allows the user to start enter a new number.
    def userInput(self, operator):
        self.userValues.append(self.unumber)
        self.unumber = ""
        self.userInputField.setText(f"{self.unumber}")
        self.userOperator.append(operator)

    # Function that calculates equation depending o which operator was used.
    def on_submit(self):
        # Appends the final user number to self.userValues before staring the calculation.
        self.userValues.append(self.unumber)
        # Clears the self.unumber string, which allows the user to start a new calculation.
        self.unumber = ""
        # IF statement to check if an operator has been chosen.
        if len(self.userOperator) > 0:
            # if statement for performing the calculation depending on which operator the user has chosen.
            if self.userOperator[0] == "+":
                self.userInputField.setText(f"{float(self.userValues[0]) + float(self.userValues[1])}")

            elif self.userOperator[0] == "-":
                self.userInputField.setText(f"{float(self.userValues[0]) - float(self.userValues[1])}")

            elif self.userOperator[0] == "*":
                self.userInputField.setText(f"{float(self.userValues[0]) * float(self.userValues[1])}")

            elif self.userOperator[0] == "/":
                self.userInputField.setText(f"{float(self.userValues[0]) / float(self.userValues[1])}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())