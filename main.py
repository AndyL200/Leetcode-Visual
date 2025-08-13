import sys
from PyQt5.QtWidgets import QApplication, QHBoxLayout, QVBoxLayout, QMainWindow, QWidget, QLabel, QGridLayout
from PyQt5.QtGui import QColor, QPalette
#args = sys.argv

#should take an external list

matrix = [["0","0","0","1","0","1","1","1"],["0","1","1","0","0","1","0","1"],["1","0","1","1","1","1","0","1"],["0","0","0","1","0","0","0","0"],["0","0","1","0","0","0","1","0"],["1","1","1","0","0","1","1","1"],["1","0","0","1","1","0","0","1"],["0","1","0","0","1","1","0","0"],["1","0","0","1","0","0","0","0"]]

class Color(QWidget):
    def __init__(self, color, text):
        super().__init__()
        self.setAutoFillBackground(True)
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor(color))
        self.setPalette(palette)
        layout = QHBoxLayout()
        layout.addWidget(QLabel(text=text))
        self.setLayout(layout)

def visualizeMatrixBinary(matrix):
    app = QApplication(sys.argv)

    main = QMainWindow()
    widget = QWidget()
    layout = QGridLayout()

    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            if str(matrix[r][c]) == '1':
                layout.addWidget(Color('white', str(matrix[r][c])), r, c)
            else:
                layout.addWidget(Color('red', str(matrix[r][c])), r, c)




    widget.setLayout(layout)
    main.setCentralWidget(widget)

    main.show()

    app.exec()

visualizeMatrix(matrix)