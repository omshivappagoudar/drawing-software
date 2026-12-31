from PySide6.QtCore import Qt
from PySide6.QtGui import QImage, QPainter, QPen
from PySide6.QtWidgets import QApplication, QWidget

from canvas import *

if __name__ == '__main__':
    app = QApplication([])
    canvas = Canvas()
    canvas.show()
    app.exec()