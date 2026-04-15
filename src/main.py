import sys
from PyQt6.QtWidgets import QApplication, QWidget
from PyQt6.QtGui import QIcon
import qtawesome as qta


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()

        # Título y tamaño base
        self.setWindowTitle("Intefaces con PyQt6")
        self.resize(800, 600)

        # Icono de ventana usando Font Awesome (fa-fa)
        # Ejemplo: icono de "desktop"
        fa_icon = qta.icon("fa5s.desktop")
        self.setWindowIcon(fa_icon)


def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
