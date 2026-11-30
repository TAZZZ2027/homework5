import os
import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel, QPushButton, QFrame
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap


class AboutWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("About - Heat Transfer Simulator")
        self.setFixedSize(480, 520)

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
            QLabel#title_label {
                font-size: 21px;
                font-weight: bold;
                color: #D97B43;
            }
            QLabel#version_label {
                font-size: 12px;
                font-weight: bold;
                color: #5C8347;
                background-color: #EEF7E8;
                border: 1.5px solid #CBE0BD;
                border-radius: 11px;
                padding: 4px 16px;
            }
            QLabel#desc_label {
                font-size: 13px;
                color: #6B6056;
            }
            QLabel#link_label {
                font-size: 14px;
                font-weight: bold;
                background-color: #FFF2E6;
                border: 1.5px solid #FAD7BD;
                border-radius: 10px;
                padding: 8px 18px;
            }
            QPushButton#close_btn {
                background-color: #B8DF9F;
                color: #2E4A1E;
                border: 1.5px solid #96C479;
                border-radius: 10px;
                padding: 9px 32px;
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
        card_layout.setContentsMargins(30, 28, 30, 28)
        card_layout.setSpacing(16)
        card_layout.setAlignment(Qt.AlignCenter)

        image_label = QLabel()
        image_label.setFixedSize(105, 105)
        image_label.setAlignment(Qt.AlignCenter)

        image_path = os.path.join(os.path.dirname(__file__), "about_image.png")
        if os.path.exists(image_path):
            pixmap = QPixmap(image_path).scaled(
                98, 98, Qt.KeepAspectRatio, Qt.SmoothTransformation
            )
            image_label.setPixmap(pixmap)
            image_label.setStyleSheet("border: 2px solid #F5B88E; border-radius: 16px;")
        else:
            image_label.setText("HEAT\nTRANSFER")
            image_label.setStyleSheet("""
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                            stop:0 #FFD8A8, stop:0.5 #F7B787, stop:1 #B8DF9F);
                color: #4A423B;
                font-weight: bold;
                font-size: 14px;
                border: 2px solid #E5A97E;
                border-radius: 52px;
            """)
        card_layout.addWidget(image_label, alignment=Qt.AlignCenter)

        title = QLabel("Heat Transfer Simulator")
        title.setObjectName("title_label")
        title.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(title)

        version = QLabel("Version 1.0  •  PySide6 OOP Project")
        version.setObjectName("version_label")
        version.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(version, alignment=Qt.AlignCenter)

        desc = QLabel(
            "An interactive physics simulation demonstrating conductive heat transfer "
            "and thermal equilibrium between two bodies."
        )
        desc.setObjectName("desc_label")
        desc.setWordWrap(True)
        desc.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(desc)

        github_link = QLabel(
            '<a href="https://github.com/TAZZZ2027/homework5" '
            'style="color: #D97B43; text-decoration: none;">'
            'View Project on GitHub &rarr;</a>'
        )
        github_link.setObjectName("link_label")
        github_link.setOpenExternalLinks(True)
        github_link.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(github_link, alignment=Qt.AlignCenter)

        close_btn = QPushButton("Close")
        close_btn.setObjectName("close_btn")
        close_btn.clicked.connect(self.close)
        card_layout.addWidget(close_btn, alignment=Qt.AlignCenter)

        main_layout.addWidget(card)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AboutWindow()
    window.show()
    sys.exit(app.exec())