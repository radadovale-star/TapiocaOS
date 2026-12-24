import sys
from arks.LIBs.pudimlib import seta

from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtWidgets import QApplication, QLineEdit, QPushButton
from PySide6.QtWidgets import QPushButton, QTextEdit, QLabel, QPlainTextEdit
def janela1():
    app = QApplication(sys.argv)

    arquivo = QFile("arks/UIs/terminal.ui")

    if not arquivo.open(QFile.ReadOnly):
        print("Erro ao abrir interface.ui")
        exit()

    loader = QUiLoader()
    janela = loader.load(arquivo)

    arquivo.close()

    if janela is None:
        print("Erro ao carregar interface!")
        sys.exit(1)

    janela.setWindowTitle("Terminal")
    janela.setFixedSize(800, 600)

    campo = janela.findChild(QLineEdit, "escrita")
    terminal_write = janela.findChild(QPlainTextEdit, "terminal")

    def coiso():
        texto = campo.Text()
        terminal_write.appendPlainText(seta + texto)
        campo.clear()

        campo.returnPressed.connect(coiso)


    janela.show()

    sys.exit(app.exec())