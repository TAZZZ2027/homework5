import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout,
    QLabel, QSlider, QDoubleSpinBox, QPushButton, QFrame
)
from PySide6.QtCore import Qt


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        # add other window
        # variables here
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Heat Transfer Simulator")
        self.resize(740, 540)

        self.setStyleSheet("""
            QWidget {
                background-color: #FAF6F0;
                color: #3A322C;
                font-family: 'Segoe UI', Arial;
                font-size: 13px;
            }
            
            QLabel {
                background-color: transparent;
                font-weight: bold;
                color: #4A4036;
            }

            QLabel#main_title {
                font-size: 20px;
                font-weight: bold;
                color: #2D2621;
            }
            QLabel#sub_title {
                font-size: 12px;
                font-weight: normal;
                color: #7A6E65;
            }

            QFrame#card_left {
                background-color: #FFF9F2;
                border: 1.5px solid #F3C69F;
                border-radius: 14px;
            }
            QFrame#card_right {
                background-color: #F6FAF2;
                border: 1.5px solid #C2DCA8;
                border-radius: 14px;
            }
            QFrame#card_center {
                background-color: #F2ECE4;
                border: 1.5px solid #D9CEBF;
                border-radius: 12px;
            }

            QDoubleSpinBox {
                background-color: #FFFFFF;
                border: 1.5px solid #D4A373;
                border-radius: 6px;
                padding: 2px 6px;
                min-width: 95px;
                min-height: 26px;
                color: #2D2621;
                font-weight: bold;
                font-size: 13px;
            }
            QDoubleSpinBox:focus {
                border: 1.5px solid #E85D04;
            }
            QDoubleSpinBox:read-only {
                background-color: #EFE9E0;
                border: 1.5px solid #C8BFA8;
                color: #4A4036;
            }
            QDoubleSpinBox::up-button, QDoubleSpinBox::down-button {
                width: 0px;
                height: 0px;
                border: none;
            }

            QSlider {
                background-color: transparent;
            }
            QSlider#left_slider::groove:vertical {
                background: #F3DFC8;
                width: 8px;
                border-radius: 4px;
            }
            QSlider#left_slider::add-page:vertical {
                background: #F48C06;
                border-radius: 4px;
            }
            QSlider#left_slider::handle:vertical {
                background: #E85D04;
                border: 2px solid #FFFFFF;
                height: 16px;
                width: 16px;
                margin: 0 -5px;
                border-radius: 9px;
            }

            QSlider#right_slider::groove:vertical {
                background: #DCEAD2;
                width: 8px;
                border-radius: 4px;
            }
            QSlider#right_slider::add-page:vertical {
                background: #93C572;
                border-radius: 4px;
            }
            QSlider#right_slider::handle:vertical {
                background: #6B9E48;
                border: 2px solid #FFFFFF;
                height: 16px;
                width: 16px;
                margin: 0 -5px;
                border-radius: 9px;
            }

            QPushButton {
                background-color: #EFE5D8;
                color: #4A4036;
                border: 1.5px solid #C9B7A2;
                border-radius: 9px;
                padding: 10px 22px;
                font-size: 14px;
                font-weight: bold;
                min-width: 110px;
            }
            QPushButton:hover {
                background-color: #F7D1BA;
                border-color: #E07A5F;
            }
            QPushButton#start_btn {
                background-color: #93C572;
                color: #1B300E;
                border: 1.5px solid #6B9E48;
                font-size: 15px;
                min-width: 140px;
            }
            QPushButton#start_btn:hover {
                background-color: #A4D384;
            }
            QPushButton#start_btn:checked {
                background-color: #F48C06;
                color: #FFFFFF;
                border: 1.5px solid #D05E00;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(25, 20, 25, 20)
        main_layout.setSpacing(18)

        header_layout = QVBoxLayout()
        header_layout.setSpacing(2)
        title = QLabel("Heat Transfer Simulation")
        title.setObjectName("main_title")
        title.setAlignment(Qt.AlignCenter)
        subtitle = QLabel("Adjust initial temperatures and physical properties to observe thermal equilibrium")
        subtitle.setObjectName("sub_title")
        subtitle.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        main_layout.addLayout(header_layout)

        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(0)

        left_card = QFrame()
        left_card.setObjectName("card_left")
        left_card_layout = QVBoxLayout(left_card)
        left_card_layout.setContentsMargins(18, 15, 18, 15)
        left_card_layout.setSpacing(12)

        left_header = QLabel("Body A (Hot)")
        left_header.setStyleSheet("font-weight: bold; font-size: 14px; color: #C85200;")
        left_header.setAlignment(Qt.AlignCenter)
        left_card_layout.addWidget(left_header)

        left_visual = QHBoxLayout()
        left_visual.setSpacing(14)
        left_visual.setAlignment(Qt.AlignCenter)

        self.left_slider = QSlider(Qt.Vertical)
        self.left_slider.setObjectName("left_slider")
        self.left_slider.setRange(0, 200)
        self.left_slider.setValue(200)
        self.left_slider.setFixedHeight(150)
        left_visual.addWidget(self.left_slider)

        self.left_body_box = QFrame()
        self.left_body_box.setFixedSize(105, 150)
        self.left_body_box.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 #FFB703, stop:0.5 #FB8500, stop:1 #E85D04);
            border: 2px solid #D05E00;
            border-radius: 10px;
        """)
        left_visual.addWidget(self.left_body_box)
        left_card_layout.addLayout(left_visual)

        left_grid = QGridLayout()
        left_grid.setVerticalSpacing(8)
        left_grid.addWidget(QLabel("Temp."), 0, 0)
        self.left_temp_spin = QDoubleSpinBox()
        self.left_temp_spin.setRange(0.0, 200.0)
        self.left_temp_spin.setDecimals(1)
        self.left_temp_spin.setValue(200.0)
        self.left_temp_spin.setSuffix(" °C")
        self.left_temp_spin.setReadOnly(True)
        self.left_temp_spin.setAlignment(Qt.AlignCenter)
        left_grid.addWidget(self.left_temp_spin, 0, 1)

        left_grid.addWidget(QLabel("Mass"), 1, 0)
        self.left_mass_spin = QDoubleSpinBox()
        self.left_mass_spin.setRange(0.1, 1000.0)
        self.left_mass_spin.setValue(10.00)
        self.left_mass_spin.setSuffix(" kg")
        self.left_mass_spin.setAlignment(Qt.AlignCenter)
        left_grid.addWidget(self.left_mass_spin, 1, 1)

        left_grid.addWidget(QLabel("H. Cap."), 2, 0)
        self.left_hcap_spin = QDoubleSpinBox()
        self.left_hcap_spin.setRange(0.01, 100.0)
        self.left_hcap_spin.setValue(0.40)
        self.left_hcap_spin.setSuffix(" J/kg°C")
        self.left_hcap_spin.setAlignment(Qt.AlignCenter)
        left_grid.addWidget(self.left_hcap_spin, 2, 1)

        left_card_layout.addLayout(left_grid)
        cards_layout.addWidget(left_card)

        bridge_layout = QVBoxLayout()
        bridge_layout.setAlignment(Qt.AlignCenter)
        bridge_layout.setSpacing(12)

        center_card = QFrame()
        center_card.setObjectName("card_center")
        center_card_layout = QVBoxLayout(center_card)
        center_card_layout.setContentsMargins(12, 10, 12, 10)
        center_card_layout.setSpacing(6)

        cond_label = QLabel("Conductivity")
        cond_label.setStyleSheet("font-weight: bold; color: #5C5046;")
        cond_label.setAlignment(Qt.AlignCenter)
        center_card_layout.addWidget(cond_label)

        self.cond_spin = QDoubleSpinBox()
        self.cond_spin.setRange(0.01, 100.0)
        self.cond_spin.setSingleStep(0.1)
        self.cond_spin.setValue(1.00)
        self.cond_spin.setSuffix(" J/s°C")
        self.cond_spin.setAlignment(Qt.AlignCenter)
        center_card_layout.addWidget(self.cond_spin)

        bridge_layout.addWidget(center_card)

        self.connector = QFrame()
        self.connector.setFixedSize(145, 18)
        self.connector.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                        stop:0 #F48C06, stop:0.5 #D5C7B2, stop:1 #93C572);
            border-top: 1px solid #B8A68E;
            border-bottom: 1px solid #B8A68E;
        """)
        bridge_layout.addWidget(self.connector)

        cards_layout.addLayout(bridge_layout)

        right_card = QFrame()
        right_card.setObjectName("card_right")
        right_card_layout = QVBoxLayout(right_card)
        right_card_layout.setContentsMargins(18, 15, 18, 15)
        right_card_layout.setSpacing(12)

        right_header = QLabel("Body B (Cold)")
        right_header.setStyleSheet("font-weight: bold; font-size: 14px; color: #4E7A30;")
        right_header.setAlignment(Qt.AlignCenter)
        right_card_layout.addWidget(right_header)

        right_visual = QHBoxLayout()
        right_visual.setSpacing(14)
        right_visual.setAlignment(Qt.AlignCenter)

        self.right_body_box = QFrame()
        self.right_body_box.setFixedSize(105, 150)
        self.right_body_box.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 #C5E1A5, stop:0.5 #93C572, stop:1 #6B9E48);
            border: 2px solid #558237;
            border-radius: 10px;
        """)
        right_visual.addWidget(self.right_body_box)

        self.right_slider = QSlider(Qt.Vertical)
        self.right_slider.setObjectName("right_slider")
        self.right_slider.setRange(0, 200)
        self.right_slider.setValue(0)
        self.right_slider.setFixedHeight(150)
        right_visual.addWidget(self.right_slider)
        right_card_layout.addLayout(right_visual)

        right_grid = QGridLayout()
        right_grid.setVerticalSpacing(8)
        right_grid.addWidget(QLabel("Temp."), 0, 0)
        self.right_temp_spin = QDoubleSpinBox()
        self.right_temp_spin.setRange(0.0, 200.0)
        self.right_temp_spin.setDecimals(1)
        self.right_temp_spin.setValue(0.0)
        self.right_temp_spin.setSuffix(" °C")
        self.right_temp_spin.setReadOnly(True)
        self.right_temp_spin.setAlignment(Qt.AlignCenter)
        right_grid.addWidget(self.right_temp_spin, 0, 1)

        right_grid.addWidget(QLabel("Mass"), 1, 0)
        self.right_mass_spin = QDoubleSpinBox()
        self.right_mass_spin.setRange(0.1, 1000.0)
        self.right_mass_spin.setValue(10.00)
        self.right_mass_spin.setSuffix(" kg")
        self.right_mass_spin.setAlignment(Qt.AlignCenter)
        right_grid.addWidget(self.right_mass_spin, 1, 1)

        right_grid.addWidget(QLabel("H. Cap."), 2, 0)
        self.right_hcap_spin = QDoubleSpinBox()
        self.right_hcap_spin.setRange(0.01, 100.0)
        self.right_hcap_spin.setValue(0.40)
        self.right_hcap_spin.setSuffix(" J/kg°C")
        self.right_hcap_spin.setAlignment(Qt.AlignCenter)
        right_grid.addWidget(self.right_hcap_spin, 2, 1)

        right_card_layout.addLayout(right_grid)
        cards_layout.addWidget(right_card)

        main_layout.addLayout(cards_layout)

        buttons_bar = QHBoxLayout()
        buttons_bar.setAlignment(Qt.AlignCenter)
        buttons_bar.setSpacing(16)

        self.graphs_btn = QPushButton("Graphs")
        buttons_bar.addWidget(self.graphs_btn)

        self.start_btn = QPushButton("Start")
        self.start_btn.setObjectName("start_btn")
        self.start_btn.setCheckable(True)
        buttons_bar.addWidget(self.start_btn)

        self.about_btn = QPushButton("About")
        buttons_bar.addWidget(self.about_btn)

        main_layout.addLayout(buttons_bar)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())