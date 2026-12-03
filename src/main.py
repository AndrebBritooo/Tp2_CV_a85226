import cv2
from gestos import DetetarGestos
from menu import MenuVirtual


def main():
    # Inicializar o detetor de gestos
    detetor = DetetarGestos()
    
    menu = MenuVirtual()

    # Inicializar a webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Erro ao abrir a webcam.")
        detetor.close()
        cap.release()
        return

    # Configurar janela em fullscreen
    cv2.namedWindow("Menu Virtual", cv2.WINDOW_NORMAL)

    cv2.setWindowProperty(
        "Menu Virtual",
        cv2.WND_PROP_FULLSCREEN,
        cv2.WINDOW_FULLSCREEN
    )

    try:
        while True:
            ret, frame = cap.read()

            if not ret:
                print("Erro ao capturar o fotograma.")
                break

            frame = cv2.flip(frame, 1)

            # Reconhecer gestos
            resultado = detetor.detect(frame)

            height, width = frame.shape[:2]

            gesture_name = "Sem mao detetada"

            # Desenhar os pontos da mao
            if  resultado.hand_landmarks:
                landmarks = resultado.hand_landmarks[0]

                for landmark in landmarks:
                    x = int(landmark.x * width)
                    y = int(landmark.y * height)

                    cv2.circle(
                        frame, (x, y), 5,
                        (0, 255, 0), -1
                    )

                gesture_name = "Gesto desconhecido"

            # Obter nome e confianca do gesto
            if resultado.gestures and resultado.gestures[0]:
                gesto = resultado.gestures[0][0]

                if gesto.score >= 0.5:
                    menu.atualizar_estado(gesto.category_name)

                gesture_name = (
                    f"{gesto.category_name} "
                    f"({gesto.score:.0%})"
                )

            # Apresentar gesto no ecra
            cv2.putText(
                frame,
                gesture_name,
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )
            menu.desenhar(frame)

            cv2.imshow("Menu Virtual", frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("q") or key == 27:
                break

            if cv2.getWindowProperty(
                "Menu Virtual", cv2.WND_PROP_VISIBLE
            ) < 1:
                break

    finally:
        detetor.close()
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
