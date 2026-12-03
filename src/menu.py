
import cv2


class MenuVirtual:

    def __init__(self):
        # Estado inicial do menu
        self.ativo = False

        # Opcoes do menu
        self.opcoes = [
            "Navegador",
            "Calculadora",
            "VS Code"
        ]

    def atualizar_estado(self, gesto):
        # Abrir o menu
        if gesto == "Open_Palm":
            self.ativo = True

        # Fechar o menu
        elif gesto == "Closed_Fist":
            self.ativo = False

    def desenhar(self, frame):
        if not self.ativo:
            return

        x = 20
        y = 80
        largura = 200
        altura = 60
        espacamento = 15

        for i, opcao in enumerate(self.opcoes):

            y1 = y + i * (altura + espacamento)
            y2 = y1 + altura

            # Fundo do botao
            cv2.rectangle(
                frame,
                (x, y1),
                (x + largura, y2),
                (40, 40, 40),
                -1
            )

            # Contorno do botao
            cv2.rectangle(
                frame,
                (x, y1),
                (x + largura, y2),
                (255, 255, 255),
                2
            )

            # Nome da opcao
            cv2.putText(
                frame,
                opcao,
                (x + 15, y1 + 38),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )
