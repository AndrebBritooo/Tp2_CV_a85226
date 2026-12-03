
import cv2


class MenuVirtual:

    def __init__(self):
        self.ativo = False

        self.opcoes = [
            "Navegador",
            "Calculadora",
            "VS Code"
        ]

        self.opcao_destacada = None

        # Dimensoes do menu
        self.x = 20
        self.y = 80
        self.largura = 200
        self.altura = 60
        self.espacamento = 15

    def atualizar_estado(self, gesto):
        if gesto == "Open_Palm":
            self.ativo = True

        elif gesto == "Closed_Fist":
            self.ativo = False
            self.opcao_destacada = None

    def limites_botao(self, i):
        x1 = self.x
        y1 = self.y + i * (self.altura + self.espacamento)

        x2 = x1 + self.largura
        y2 = y1 + self.altura

        return x1, y1, x2, y2

    def atualizar_cursor(self, cursor):
        self.opcao_destacada = None

        if not self.ativo or cursor is None:
            return

        cursor_x, cursor_y = cursor

        for i, opcao in enumerate(self.opcoes):

            x1, y1, x2, y2 = self.limites_botao(i)

            # Verificar se o cursor esta dentro do botao
            if x1 <= cursor_x <= x2 and y1 <= cursor_y <= y2:
                self.opcao_destacada = opcao
                break

    def desenhar(self, frame):
        if not self.ativo:
            return

        for i, opcao in enumerate(self.opcoes):

            x1, y1, x2, y2 = self.limites_botao(i)

            # Cor do botao
            if opcao == self.opcao_destacada:
                cor = (0, 150, 0)
            else:
                cor = (40, 40, 40)

            # Fundo
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                cor,
                -1
            )

            # Contorno
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (255, 255, 255),
                2
            )

            # Texto
            cv2.putText(
                frame,
                opcao,
                (x1 + 15, y1 + 38),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )
