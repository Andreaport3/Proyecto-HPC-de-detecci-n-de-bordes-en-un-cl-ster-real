import cv2
import os
import glob
import csv
import time
import argparse
from concurrent.futures import ProcessPoolExecutor

# Configuración
ENTRADA = os.environ.get("ENTRADA", "dataset/imagenes")
SALIDA = os.environ.get("SALIDA", "salida")
RESULTADOS = os.environ.get("RESULTADOS", "resultados")
TOTAL_TAREAS = 16


def obtener_imagenes():
    extensiones = ["*.jpg", "*.jpeg", "*.png", "*.bmp"]
    archivos = []

    for extension in extensiones:
        archivos.extend(glob.glob(os.path.join(ENTRADA, extension)))

    return sorted(archivos)


def crear_tareas(archivos, planificador):
    tareas = [[] for _ in range(TOTAL_TAREAS)]

    if not archivos:
        return tareas

    if planificador == "block":
        for i, archivo in enumerate(archivos):
            tarea = min(
                i * TOTAL_TAREAS // len(archivos),
                TOTAL_TAREAS - 1
            )
            tareas[tarea].append(archivo)

    elif planificador == "lpt":
        cargas = [0] * TOTAL_TAREAS

        archivos_ordenados = sorted(
            archivos,
            key=lambda archivo: os.path.getsize(archivo),
            reverse=True
        )

        for archivo in archivos_ordenados:
            tarea = cargas.index(min(cargas))
            tareas[tarea].append(archivo)
            cargas[tarea] += os.path.getsize(archivo)

    return tareas


def procesar_tarea(datos):
    tarea_id, archivos = datos
    tiempos = []

    os.makedirs(SALIDA, exist_ok=True)

    for archivo in archivos:
        inicio = time.perf_counter()

        imagen = cv2.imread(archivo, cv2.IMREAD_GRAYSCALE)

        if imagen is None:
            print(f"No se pudo leer: {archivo}")
            continue

        bordes = cv2.Canny(imagen, 100, 200)

        nombre = os.path.basename(archivo)
        destino = os.path.join(SALIDA, nombre)

        cv2.imwrite(destino, bordes)

        duracion = time.perf_counter() - inicio
        tiempos.append((nombre, duracion))

    return tarea_id, tiempos


def guardar_csv(registros, planificador, paralelismo):
    os.makedirs(RESULTADOS, exist_ok=True)

    ruta = os.path.join(
        RESULTADOS,
        f"mediciones_{planificador}_p{paralelismo}.csv"
    )

    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([
            "tarea", "imagen", "tiempo_segundos",
            "planificador", "paralelismo"
        ])

        for tarea_id, imagen, tiempo in registros:
            escritor.writerow([
                tarea_id, imagen, f"{tiempo:.8f}",
                planificador, paralelismo
            ])

    print(f"CSV guardado en: {ruta}")


def guardar_csv_tarea(registros, planificador, paralelismo, tarea_id):
    os.makedirs(RESULTADOS, exist_ok=True)

    ruta = os.path.join(
        RESULTADOS,
        f"mediciones_{planificador}_p{paralelismo}_t{tarea_id}.csv"
    )

    with open(ruta, "w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([
            "tarea", "imagen", "tiempo_segundos",
            "planificador", "paralelismo"
        ])

        for imagen, tiempo in registros:
            escritor.writerow([
                tarea_id, imagen, f"{tiempo:.8f}",
                planificador, paralelismo
            ])

    print(f"CSV de tarea guardado en: {ruta}")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--planificador",
        choices=["block", "lpt"],
        default="block"
    )

    parser.add_argument(
        "--paralelismo",
        type=int,
        choices=[1, 2, 4, 8],
        default=1
    )

    args = parser.parse_args()

    archivos = obtener_imagenes()

    if not archivos:
        print("No se encontraron imágenes en:", ENTRADA)
        return

    tareas = crear_tareas(archivos, args.planificador)

    print("\n===== DETECCIÓN DE BORDES =====")
    print("Imágenes:", len(archivos))
    print("Tareas:", TOTAL_TAREAS)
    print("Planificador:", args.planificador)
    print("Paralelismo:", args.paralelismo)

    inicio_total = time.perf_counter()

    # MODO KUBERNETES: cada Pod procesa una sola tarea.
    indice_tarea = os.environ.get("JOB_COMPLETION_INDEX")

    if indice_tarea is not None:
        tarea_id = int(indice_tarea)

        if tarea_id < 0 or tarea_id >= TOTAL_TAREAS:
            raise ValueError(
                f"Índice de tarea inválido: {tarea_id}"
            )

        print("Modo: Kubernetes Indexed Job")
        print("Índice de tarea asignado:", tarea_id)

        resultado = procesar_tarea((tarea_id, tareas[tarea_id]))
        _, tiempos = resultado

        registros = []
        for imagen, tiempo in tiempos:
            print(f"  {imagen}: {tiempo:.6f} segundos")
            registros.append((imagen, tiempo))

        guardar_csv_tarea(
            registros,
            args.planificador,
            args.paralelismo,
            tarea_id
        )

        procesadas = len(registros)
        promedio = (
            sum(tiempo for _, tiempo in registros) / procesadas
            if procesadas else 0
        )

    # MODO LOCAL: conserva el benchmark original.
    else:
        print("Modo: ejecución local")

        trabajos = [
            (i, tarea)
            for i, tarea in enumerate(tareas)
            if tarea
        ]

        with ProcessPoolExecutor(
            max_workers=args.paralelismo
        ) as executor:
            resultados = list(
                executor.map(procesar_tarea, trabajos)
            )

        registros = []
        procesadas = 0

        for tarea_id, tiempos in resultados:
            print(f"\nTarea {tarea_id}: {len(tiempos)} imágenes")

            for imagen, tiempo in tiempos:
                print(f"  {imagen}: {tiempo:.6f} segundos")
                registros.append((tarea_id, imagen, tiempo))
                procesadas += 1

        guardar_csv(
            registros,
            args.planificador,
            args.paralelismo
        )

        promedio = (
            sum(registro[2] for registro in registros) / procesadas
            if procesadas else 0
        )

    tiempo_total = time.perf_counter() - inicio_total

    print("\n===== RESUMEN =====")
    print("Imágenes procesadas:", procesadas)
    print("Tiempo total:", f"{tiempo_total:.6f}", "segundos")
    print("Tiempo promedio por imagen:", f"{promedio:.6f}", "segundos")


if __name__ == "__main__":
    main()
