from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QPushButton
)
from PyQt6.QtCore import Qt
import qtawesome as qta


class DashboardWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("My Dashboard - UI-PyQt6")
        self.resize(1110, 650)

        icon = qta.icon("fa5s.chart-bar")
        self.setWindowIcon(icon)

        self.build_ui()

    def build_ui(self):
        # LAYOUT PRINCIPAL
        main_layout = QHBoxLayout(self)

        # SIDEBAR
        sidebar = QVBoxLayout()
        sidebar.setContentsMargins(10, 10, 10, 10)
        sidebar.setSpacing(15)

        # BOTONES DEL SIDEBAR
        btn_dashboard = QPushButton(" Dashboard")
        btn_dashboard.setIcon(qta.icon("fa5s.tachometer-alt"))

        btn_users = QPushButton(" Usuarios")
        btn_users.setIcon(qta.icon("fa5s.users"))

        btn_settings = QPushButton(" Configuración")
        btn_settings.setIcon(qta.icon("fa5s.cog"))

        sidebar.addWidget(btn_dashboard)
        sidebar.addWidget(btn_users)
        sidebar.addWidget(btn_settings)
        sidebar.addStretch()

        # CONTENEDOR PRINCIPAL
        content_container = QVBoxLayout()
        content_container.setContentsMargins(10, 10, 10, 10)
        content_container.setSpacing(10)

        # TOPBAR
        topbar = QHBoxLayout()
        lbl_title = QLabel("Panel Principal")
        lbl_title.setStyleSheet("font-size: 20px; font-weight: bold;")
        topbar.addWidget(lbl_title)
        topbar.addStretch()

        # CONTENIDO CENTRAL
        content = QLabel("Contenido del dashboard")
        content.setAlignment(Qt.AlignmentFlag.AlignCenter)
        content.setStyleSheet("font-size: 16px;")

        content_container.addLayout(topbar)
        content_container.addWidget(content)

        # ENSAMBLAR TODO
        main_layout.addLayout(sidebar, 1)
        main_layout.addLayout(content_container, 4)

        self.setLayout(main_layout)
