import sys
from arks.LIBs.pudimlib import seta
import arks.LIBs.pudimlib as p
import arks.LIBs.cafelib as c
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
    janela.setFixedSize(820, 535)

    campo = janela.findChild(QLineEdit, "escrita")
    terminal_write = janela.findChild(QPlainTextEdit, "terminal")

    terminal_write.setReadOnly(True)
    terminal_write.appendPlainText("Seja bem-vindo ao tapiocaOS\nPara ver os comandos digite (help)")
    terminal_write.appendPlainText(seta)
    def coiso():
        texto = campo.text()
        terminal_write.appendPlainText(seta + texto)

        if texto.strip() == "info":
            terminal_write.appendPlainText(c.info())

        elif texto.strip() == "help":
            terminal_write.appendPlainText(c.help())

        elif texto.strip() == "exit":
            janela.close()

        elif texto.strip() == "clear":
            terminal_write.clear()

        elif texto.startswith("calc "):
            expressao = texto[5:]
            resultado = c.calc(expressao)
            terminal_write.appendPlainText(resultado)

        elif texto.strip() == "calch":
            terminal_write.appendPlainText(c.calch())
        


        campo.clear()

    campo.returnPressed.connect(coiso)


    janela.show()

    sys.exit(app.exec())