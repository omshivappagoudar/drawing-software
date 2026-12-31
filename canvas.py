from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtGui import QImage, QKeySequence, QPainter, QPen, QShortcut

class Canvas(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My Drawing App")
        self.setFixedSize(800, 500)

        # This stores everything drawn
        self.image = QImage(800, 500, QImage.Format.Format_RGB32)
        self.image.fill(Qt.GlobalColor.white)

        # This stores brush info
        self.brush_color = Qt.GlobalColor.blue
        self.brush_size = 6
        self.brush_radius = self.brush_size / 2

        # This stores the past
        self.previous_point = None
        self.undo_history = []
        self.undo_shortcut = QShortcut(
            QKeySequence(QKeySequence.StandardKey.Undo), self
        )
        self.undo_shortcut.activated.connect(self.undo)

    def paintEvent(self, event):
        # Show image in the window
        with QPainter(self) as painter:
            painter.drawImage(0, 0, self.image)

    def mousePressEvent(self, event):
        self.undo_history.append(self.image.copy())

        if event.button() == Qt.MouseButton.LeftButton:
            point = event.position().toPoint()
            self.previous_point = point

            # Draw a dot so a single click leaves a mark
            with QPainter(self.image) as painter:
                painter.setPen(Qt.PenStyle.NoPen)
                painter.setBrush(self.brush_color)
                painter.drawEllipse(point, self.brush_radius, self.brush_radius)

            self.update()

    def mouseMoveEvent(self, event):
        if self.previous_point is None:
            return

        point = event.position().toPoint()

        with QPainter(self.image) as painter:
            pen = QPen(self.brush_color, self.brush_size)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            painter.setPen(pen)
            painter.drawLine(self.previous_point, point)

        self.previous_point = point
        self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.previous_point = None

    def undo(self):
        if self.undo_history:
            self.image = self.undo_history.pop()
            self.update()