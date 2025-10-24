from PyQt5 import uic, QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow
from random import randint
import sys

class JogoAdivinhacao(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("seu_pc.ui", self)  
        
       
        self.computador = randint(0, 10)
        self.palpites = 0
        self.acertou = False

       
        self.pushButton.clicked.connect(self.verificar_palpite)
        

    def verificar_palpite(self):
        """Função executada quando clica no botão"""
        if self.acertou:
            self.listWidget.addItem("🎉 Você já acertou! Clique em 'Reiniciar' para jogar novamente.")
            return

        # Lê o texto digitado no QTextEdit
        texto = self.textEdit.toPlainText().strip()

        # Verifica se o valor é numérico
        if not texto.isdigit():
            return

        jogador = int(texto)
        self.palpites += 1

        
        if jogador == self.computador:
            self.acertou = True
            self.listWidget.addItem(f"🎯 Você acertou com {self.palpites} palpites! PARABÉNS!")
        elif jogador < self.computador:
            self.listWidget.addItem("📈 Mais... tente novamente!")
        else:
            self.listWidget.addItem("📉 Menos... tente novamente!")

       
        self.textEdit.clear()

# --- Execução do programa ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    seu_computador = JogoAdivinhacao()
    seu_computador.show()
    sys.exit(app.exec_())
