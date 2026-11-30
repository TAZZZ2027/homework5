import sys
import webbrowser
from pathlib import Path
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QFrame
)
from PySide6.QtGui import QPixmap, QPainter, QPainterPath
from PySide6.QtCore import Qt, Signal


class ClickableLabel(QLabel):
    clicked = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setCursor(Qt.PointingHandCursor)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.clicked.emit()


def get_circular_pixmap(image_path: Path, size: int) -> QPixmap:
    src = QPixmap(str(image_path))
    if src.isNull():
        return QPixmap()

    scaled = src.scaled(
        size, size, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation
    )
    x = (scaled.width() - size) // 2
    y = (scaled.height() - size) // 2
    cropped = scaled.copy(x, y, size, size)

    circular = QPixmap(size, size)
    circular.fill(Qt.transparent)

    painter = QPainter(circular)
    painter.setRenderHint(QPainter.Antialiasing)
    path = QPainterPath()
    path.addEllipse(0, 0, size, size)
    painter.setClipPath(path)
    painter.drawPixmap(0, 0, cropped)
    painter.end()

    return circular


class AboutWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("aboutWindow")
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("About Me")
        self.setFixedSize(430, 530)

        self.setStyleSheet("""
            QWidget {
                background-color: #FDF8F2;
                color: #4A423B;
                font-family: 'Segoe UI', Arial;
                font-size: 13px;
            }
            QFrame#about_card {
                background-color: #FFFDF9;
                border: 2px solid #F7D6BF;
                border-radius: 18px;
            }
            QLabel {
                background-color: transparent;
            }
            QLabel#aboutName {
                font-size: 22px;
                font-weight: bold;
                color: #D97B43;
            }
            QLabel#aboutEmail {
                font-size: 13px;
                font-weight: bold;
                color: #5C8347;
                background-color: #EEF7E8;
                border: 1.5px solid #CBE0BD;
                border-radius: 11px;
                padding: 5px 18px;
            }
            QLabel#aboutPicture {
                border: 3px solid #F5B88E;
                border-radius: 90px;
                background-color: #FFF6EE;
            }
            QPushButton#github_btn {
                background-color: #FFF2E6;
                color: #D97B43;
                border: 1.5px solid #FAD7BD;
                border-radius: 10px;
                padding: 8px 22px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton#github_btn:hover {
                background-color: #FFE4CC;
                border-color: #E89B65;
            }
            QPushButton#close_btn {
                background-color: #B8DF9F;
                color: #2E4A1E;
                border: 1.5px solid #96C479;
                border-radius: 10px;
                padding: 8px 34px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton#close_btn:hover {
                background-color: #C7E8B2;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(24, 24, 24, 24)

        card = QFrame()
        card.setObjectName("about_card")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(28, 26, 28, 24)
        card_layout.setSpacing(14)
        card_layout.setAlignment(Qt.AlignCenter)

        self.my_picture = ClickableLabel()
        self.my_picture.setObjectName("aboutPicture")
        self.my_picture.setFixedSize(180, 180)
        self.my_picture.setAlignment(Qt.AlignCenter)

        image_path = Path(__file__).with_name("Eeyore.jpg")
        circular_pixmap = get_circular_pixmap(image_path, 174)
        if not circular_pixmap.isNull():
            self.my_picture.setPixmap(circular_pixmap)
        else:
            self.my_picture.setText("Tal Zer")

        self.my_picture.clicked.connect(self.open_facebook_video)
        card_layout.addWidget(self.my_picture, alignment=Qt.AlignCenter)

        self.my_name = QLabel("Tal Zer")
        self.my_name.setObjectName("aboutName")
        self.my_name.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(self.my_name)

        self.my_email = QLabel("Tal.Zer@s.afeka.ac.il")
        self.my_email.setObjectName("aboutEmail")
        self.my_email.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(self.my_email, alignment=Qt.AlignCenter)

        github_btn = QPushButton("GitHub Repository")
        github_btn.setObjectName("github_btn")
        github_btn.setCursor(Qt.PointingHandCursor)
        github_btn.clicked.connect(self.open_github)
        card_layout.addWidget(github_btn, alignment=Qt.AlignCenter)

        close_btn = QPushButton("Close")
        close_btn.setObjectName("close_btn")
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.clicked.connect(self.close)
        card_layout.addWidget(close_btn, alignment=Qt.AlignCenter)

        main_layout.addWidget(card)

    def open_facebook_video(self):
        webbrowser.open("https://www.facebook.com/reel/1131406196065440")

    def open_github(self):
        webbrowser.open("https://github.com/TAZZZ2027/homework5")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AboutWindow()
    window.show()
    sys.exit(app.exec())