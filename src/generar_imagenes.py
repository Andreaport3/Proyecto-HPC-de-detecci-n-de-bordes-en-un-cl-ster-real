
import cv2
import numpy as np
import os

CARPETA = "entrada"
os.makedirs(CARPETA, exist_ok=True)

for i in range(10):
    imagen = np.zeros((512, 512, 3), dtype=np.uint8)

    # Dibujar figuras geométricas
    cv2.rectangle(imagen, (50, 50), (200, 200), (255, 255, 255), -1)
    cv2.circle(imagen, (350, 150), 80, (180, 180, 180), -1)
    cv2.line(imagen, (50, 400), (450, 300), (255, 255, 255), 8)

    # Agregar variación para cada imagen
    cv2.putText(
        imagen,
        f"Imagen {i + 1}",
        (100, 470),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 255),
        2
    )

    ruta = os.path.join(CARPETA, f"imagen_{i + 1:02d}.png")
    cv2.imwrite(ruta, imagen)

print("Se generaron 10 imágenes de prueba.")

