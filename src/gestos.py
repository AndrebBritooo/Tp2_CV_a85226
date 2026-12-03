import cv2
import mediapipe as mp
import time
from pathlib import Path


class DetetarGestos:

    def __init__(self):
        # Localizacao do modelo pre-treinado
        model_path = (
            Path(__file__).resolve().parent.parent
            / "models"
            / "gesture_recognizer.task"
        )

        # Configuracao do Gesture Recognizer
        options = mp.tasks.vision.GestureRecognizerOptions(
                base_options=mp.tasks.BaseOptions(
                model_asset_buffer=model_path.read_bytes()
            ),
            running_mode=mp.tasks.vision.RunningMode.VIDEO,
            num_hands=1
        )

        self.recognizer = (
            mp.tasks.vision.GestureRecognizer
            .create_from_options(options)
        )

        self.last_timestamp = -1

    def detect(self, frame):
        # Converter imagem de BGR para RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Criar imagem MediaPipe
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb_frame
        )

        # Obter timestamp crescente em milissegundos
        timestamp = max(
            time.monotonic_ns() // 1_000_000,
            self.last_timestamp + 1
        )
        self.last_timestamp = timestamp

        # Reconhecer gestos e pontos da mao
        result = self.recognizer.recognize_for_video(
            mp_image, timestamp
        )

        return result

    def close(self):
        self.recognizer.close()
