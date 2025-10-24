from PyQt5 import uic, QtWidgets
from PyQt5.QtWidgets import QApplication, QMainWindow
from random import randint
import sys

class JogoAdivinhacao(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("seu_pc.ui", self)  # carrega o arquivo .ui criado no Qt Designer
        
        # Gera número aleatório do computador
        self.computador = randint(0, 10)
        self.palpites = 0
        self.acertou = False

        # Conecta o botão ao método que verifica o palpite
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
            # self.listWidget.addItem("⚠️ Digite um número inteiro entre 0 e 10!")
            return

        jogador = int(texto)
        self.palpites += 1

        # Verifica o palpite
        if jogador == self.computador:
            self.acertou = True
            self.listWidget.addItem(f"🎯 Você acertou com {self.palpites} palpites! PARABÉNS!")
        elif jogador < self.computador:
            self.listWidget.addItem("📈 Mais... tente novamente!")
        else:
            self.listWidget.addItem("📉 Menos... tente novamente!")

        # Limpa o campo de texto para o próximo palpite
        self.textEdit.clear()

# --- Execução do programa ---
if __name__ == "__main__":
    app = QApplication(sys.argv)
    seu_computador = JogoAdivinhacao()
    seu_computador.show()
    sys.exit(app.exec_())
