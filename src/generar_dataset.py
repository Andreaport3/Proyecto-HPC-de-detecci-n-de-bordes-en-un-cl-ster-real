import cv2
import numpy as np
import os

CARPETA = "dataset/imagenes"
TOTAL = 64
TAMANO = 512

os.makedirs(CARPETA, exist_ok=True)

rng = np.random.default_rng(42)

for i in range(TOTAL):
    imagen = np.zeros((TAMANO, TAMANO, 3), dtype=np.uint8)

    tipo = i % 4

    if tipo == 0:
        # Figuras geométricas
        for _ in range(12):
            color = int(rng.integers(80, 256))
            x1, y1 = rng.integers(0, 400, size=2)
            x2, y2 = x1 + 50, y1 + 50
            cv2.rectangle(imagen, (int(x1), int(y1)),
                          (int(x2), int(y2)), (color, color, color), -1)

    elif tipo == 1:
        # Círculos y líneas
        for _ in range(12):
            x, y = rng.integers(50, 462, size=2)
            radio = int(rng.integers(15, 65))
            color = int(rng.integers(80, 256))
            cv2.circle(imagen, (int(x), int(y)), radio,
                       (color, color, color), -1)

    elif tipo == 2:
        # Patrones y texturas
        ruido = rng.integers(0, 256, (TAMANO, TAMANO), dtype=np.uint8)
        imagen = cv2.cvtColor(ruido, cv2.COLOR_GRAY2BGR)
        for y in range(0, TAMANO, 64):
            cv2.line(imagen, (0, y), (TAMANO, y),
                     (255, 255, 255), 2)

    else:
        # Líneas y polígonos
        for _ in range(15):
            puntos = rng.integers(0, TAMANO, (3, 2))
            color = int(rng.integers(80, 256))
            cv2.polylines(imagen, [puntos], True,
                          (color, color, color), 3)

    nombre = f"imagen_{i + 1:03d}.png"
    ruta = os.path.join(CARPETA, nombre)

    cv2.imwrite(ruta, imagen)

print(f"Dataset generado: {TOTAL} imágenes")
print(f"Dimensiones: {TAMANO} x {TAMANO}")
print(f"Ubicación: {CARPETA}")
