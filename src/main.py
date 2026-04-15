#Voy a usar las herramientas del systema
import sys
# De esta librería  ------  Dame - 1) El motor de la app - 2) - Una ventana - (un contenedor vacío)
from PyQt6.QtWidgets import QApplication, QWidget
import qtawesome as qta

# DECLARACIÓN BÁSICA PARA APRENDER 
# Creando el motor de la aplicación
# app = QApplication(sys.argv)
# Creación de una ventana - (Contenedor vacío)
# windows = QWidget()
# Configuración (Texto - Tamaño - Icono)
# windows.setWindowTitle("Diseño de interfaces con PyQt6")
# windows.resize(400,300)
# Mostramos la ventana - (Contenedor vacío)
# windows.show()
# Iniciar loop
# sys.exit(app.exec())

# DECLARACIÓN PRO - OBJETO CONTENEDOR PRINCIPAL - [LA VENTANA]
class MainWindows(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Desarrollo Interfaces - UI-PyQt6")
        self.resize(800,450)

        # AGREMOS UN ICONO 
        icon = qta.icon("fa5s.square-full")
        self.setWindowIcon(icon)


def main():
    app = QApplication(sys.argv)
    windows = MainWindows()
    windows.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()

