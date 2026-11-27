
import cv2
import os
import time
import glob
import csv

ENTRADA = os.environ.get("ENTRADA", "entrada")
SALIDA = os.environ.get("SALIDA", "salida")

def detectar_bordes(imagen_path):
    inicio = time.perf_counter()

    imagen = cv2.imread(imagen_path, cv2.IMREAD_GRAYSCALE)

    if imagen is None:
        print(f"No se pudo leer: {imagen_path}")
        return None

    bordes = cv2.Canny(imagen, 100, 200)

    nombre = os.path.basename(imagen_path)
    destino = os.path.join(SALIDA, nombre)

    cv2.imwrite(destino, bordes)

    tiempo = time.perf_counter() - inicio

    return tiempo

def main():
    os.makedirs(SALIDA, exist_ok=True)

    extensiones = ["*.jpg", "*.jpeg", "*.png", "*.bmp"]
    archivos = []

    for extension in extensiones:
        archivos.extend(glob.glob(os.path.join(ENTRADA, extension)))

    archivos.sort()

    if not archivos:
        print("No se encontraron imágenes en", ENTRADA)
        return

    tiempos = []

    for archivo in archivos:
        tiempo = detectar_bordes(archivo)

        if tiempo is not None:
            tiempos.append(tiempo)
            print(f"Procesada: {os.path.basename(archivo)} | {tiempo:.6f} segundos")

    if tiempos:
        promedio = sum(tiempos) / len(tiempos)

        print("\n===== RESULTADOS =====")
        print(f"Imágenes procesadas: {len(tiempos)}")
        print(f"Tiempo total: {sum(tiempos):.6f} segundos")
        print(f"Tiempo promedio: {promedio:.6f} segundos")

if __name__ == "__main__":
    main()
