import sys

from blob_finder import BlobFinder
from PyQt6.QtGui import QColor, QPainter
from PyQt6.QtWidgets import QApplication, QWidget

img = [
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 0, 1, 1, 0, 0, 1, 0, 1, 1],
    [0, 1, 1, 1, 1, 0, 1, 1, 1, 0],
    [0, 1, 1, 1, 0, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
    [0, 0, 1, 1, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 1, 1, 0, 0, 0, 0],
]


class GridWidget(QWidget):
    def paintEvent(self, event):
        blob_finder = BlobFinder(img)
        blob_finder.find_blobs()
        painter = QPainter(self)
        size = 50
        for i, row in enumerate(img):
            for j, value in enumerate(row):
                color = QColor("gray") if value == 0 else QColor("lightblue")
                painter.fillRect(j * size, i * size, size, size, color)
                painter.drawRect(j * size, i * size, size, size)

        for blob in blob_finder.blobs:
            self.drawX(painter, int(blob.centroid()[0]), int(blob.centroid()[1]), size)

    def drawX(self, painter, x, y, size):
        padding = 10
        painter.drawLine(
            x * size + padding,
            y * size + padding,
            (x + 1) * size - padding,
            (y + 1) * size - padding,
        )
        painter.drawLine(
            (x + 1) * size - padding,
            y * size + padding,
            x * size + padding,
            (y + 1) * size - padding,
        )


app = QApplication(sys.argv)
window = GridWidget()
window.resize(500, 500)
window.show()
sys.exit(app.exec())
