import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout,
    QComboBox, QPushButton, QFrame
)
from PySide6.QtCore import Qt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure


class GraphWindow(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Graph Window")
        self.resize(680, 440)

        self.setStyleSheet("""
            QWidget {
                background-color: #FDF8F2;
                color: #4A423B;
                font-family: 'Segoe UI', Arial;
                font-size: 13px;
            }
            QFrame#plot_card {
                background-color: #FFFFFF;
                border: 1.5px solid #E5D7C6;
                border-radius: 14px;
            }
            QComboBox {
                background-color: #FFFFFF;
                border: 1.5px solid #D4A373;
                border-radius: 8px;
                padding: 7px 12px;
                min-width: 135px;
                font-weight: bold;
                color: #4A423B;
            }
            QComboBox:hover {
                border-color: #D97B43;
            }
            QPushButton {
                background-color: #EFE5D8;
                color: #4A423B;
                border: 1.5px solid #C9B7A2;
                border-radius: 9px;
                padding: 9px 18px;
                font-size: 14px;
                font-weight: bold;
                min-width: 135px;
            }
            QPushButton:hover {
                background-color: #F7D1BA;
                border-color: #E07A5F;
            }
            QPushButton#draw_btn {
                background-color: #B8DF9F;
                color: #2E4A1E;
                border: 1.5px solid #96C479;
            }
            QPushButton#draw_btn:hover {
                background-color: #C7E8B2;
            }
        """)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(18)

        plot_card = QFrame()
        plot_card.setObjectName("plot_card")
        plot_layout = QVBoxLayout(plot_card)
        plot_layout.setContentsMargins(10, 10, 10, 10)

        self.figure = Figure(figsize=(5, 4), dpi=100)
        self.figure.patch.set_facecolor("#FFFFFF")
        self.canvas = FigureCanvas(self.figure)
        self.ax = self.figure.add_subplot(111)
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Temperature (°C)")
        self.figure.tight_layout()

        plot_layout.addWidget(self.canvas)
        main_layout.addWidget(plot_card, stretch=3)

        controls_layout = QVBoxLayout()
        controls_layout.setAlignment(Qt.AlignTop)
        controls_layout.setSpacing(12)

        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2", "Both"])
        controls_layout.addWidget(self.body_combo)

        self.draw_btn = QPushButton("Draw")
        self.draw_btn.setObjectName("draw_btn")
        controls_layout.addWidget(self.draw_btn)

        self.clear_btn = QPushButton("Clear")
        controls_layout.addWidget(self.clear_btn)

        self.export_btn = QPushButton("Export to CSV")
        controls_layout.addWidget(self.export_btn)

        main_layout.addLayout(controls_layout, stretch=1)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GraphWindow()
    window.show()
    sys.exit(app.exec())