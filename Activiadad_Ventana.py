import sys
from PySide6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton

class MiniApp(QWidget):
    def __init__(self):
        super().__init__()

        # Configuración inicial de la ventana
        self.setWindowTitle("Mini App PySide6")
        self.setGeometry(200, 200, 300, 150)

        # Layout
        layout = QVBoxLayout()

        # Texto inicial
        self.label = QLabel("Hola k ase")
        layout.addWidget(self.label)

        # Botón
        self.button = QPushButton("Cambiar texto")
        self.button.clicked.connect(self.on_button_click)
        layout.addWidget(self.button)

        self.setLayout(layout)

        # Mensaje en consola al arrancar
        print("Aplicación iniciada ✅")

    def on_button_click(self):
        self.label.setText("¡Texto cambiado! 🎉")
        print("Botón presionado, texto cambiado.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MiniApp()
    window.show()
    sys.exit(app.exec())
