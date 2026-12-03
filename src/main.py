from contextlib import closing, contextmanager

import cv2

from gestos import DetetarGestos
from menu import MenuVirtual


NOME_JANELA = "Menu Virtual"
INDICE_WEBCAM = 0
CONFIANCA_MINIMA = 0.5
INDICE_PONTA_INDICADOR = 8
TECLA_ESC = 27


@contextmanager
def configurar_webcam():
    webcam = cv2.VideoCapture(INDICE_WEBCAM)
    try:
        disponivel = webcam.isOpened()
        if not disponivel:
            print("Erro ao abrir a webcam.")
        yield webcam if disponivel else None
    finally:
        webcam.release()


def configurar_janela():
    cv2.namedWindow(NOME_JANELA, cv2.WINDOW_NORMAL)
    cv2.setWindowProperty(
        NOME_JANELA, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN
    )


def interpretar_gesto(resultado):
    if resultado.gestures and resultado.gestures[0]:
        gesto = resultado.gestures[0][0]
        texto = f"{gesto.category_name} ({gesto.score:.0%})"
        # A confiança limita a ação do menu. O texto é sempre apresentado.
        if gesto.score >= CONFIANCA_MINIMA:
            return texto, gesto.category_name
        return texto, None

    if resultado.hand_landmarks:
        return "Gesto desconhecido", None
    return "Sem mao detetada", None


def desenhar_landmarks(fotograma, pontos):
    for posicao in pontos:
        cv2.circle(fotograma, posicao, 5, (0, 255, 0), -1)


def obter_cursor(pontos, menu_ativo):
    if pontos is None or not menu_ativo:
        return None
    return pontos[INDICE_PONTA_INDICADOR]


def apresentar_informacoes(fotograma, texto_gesto):
    cv2.putText(
        fotograma, texto_gesto, (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2
    )


def processar_fotograma(fotograma, detetor, menu):
    fotograma = cv2.flip(fotograma, 1)
    resultado = detetor.detect(fotograma)

    pontos = None
    if resultado.hand_landmarks:
        altura, largura = fotograma.shape[:2]
        # O desenho e o cursor usam as mesmas coordenadas em píxeis.
        pontos = [
            (int(ponto.x * largura), int(ponto.y * altura))
            for ponto in resultado.hand_landmarks[0]
        ]
        desenhar_landmarks(fotograma, pontos)

    texto_gesto, gesto_aceite = interpretar_gesto(resultado)
    if gesto_aceite is not None:
        menu.atualizar_estado(gesto_aceite)
    apresentar_informacoes(fotograma, texto_gesto)

    cursor = obter_cursor(pontos, menu.ativo)
    menu.atualizar_cursor(cursor)
    menu.desenhar(fotograma)
    if cursor is not None:
        cv2.circle(fotograma, cursor, 10, (255, 255, 0), 2)

    return fotograma


def executar_sessao(webcam, detetor, menu):
    while True:
        leitura_ok, fotograma = webcam.read()
        if not leitura_ok:
            print("Erro ao capturar o fotograma.")
            break

        imagem = processar_fotograma(fotograma, detetor, menu)
        cv2.imshow(NOME_JANELA, imagem)

        tecla = cv2.waitKey(1) & 0xFF
        if tecla in (ord("q"), TECLA_ESC):
            break
        if cv2.getWindowProperty(NOME_JANELA, cv2.WND_PROP_VISIBLE) < 1:
            break


def main():
    with closing(DetetarGestos()) as detetor:
        menu = MenuVirtual()
        with configurar_webcam() as webcam:
            if webcam is None:
                return

            try:
                configurar_janela()
                executar_sessao(webcam, detetor, menu)
            finally:
                cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
