
import cv2


def main():
    # Inicializar a webcam
    cap = cv2.VideoCapture(0)

    # Verificar se a webcam foi aberta
    if not cap.isOpened():
        print("Erro ao abrir a webcam.")
        return
    
    # Criar a janela
    cv2.namedWindow("Menu Virtual", cv2.WINDOW_NORMAL)

    # Colocar a janela em fullscreen
    cv2.setWindowProperty(
        "Menu Virtual",
        cv2.WND_PROP_FULLSCREEN,
        cv2.WINDOW_FULLSCREEN
    )
    
    while True:
        # Capturar um fotograma
        ret, frame = cap.read()

        if not ret:
            print("Erro ao capturar o fotograma.")
            break

        # Espelhar a imagem horizontalmente
        frame = cv2.flip(frame, 1)

        # Apresentar a imagem da webcam
        cv2.imshow("Menu Virtual", frame)



        # termina ao pressionar "q"
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

        # termina ao fechar a janela no X
        if cv2.getWindowProperty("Menu Virtual", cv2.WND_PROP_VISIBLE) < 1:
            break

    # Libertar os recursos
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
