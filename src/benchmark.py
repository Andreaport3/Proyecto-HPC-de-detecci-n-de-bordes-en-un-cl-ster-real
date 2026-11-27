
import subprocess
import csv
import re
import time
import os

PLANIFICADORES = ["block", "lpt"]
PARALELISMOS = [1, 2, 4, 8]
REPETICIONES = 3

RESULTADOS = "resultados"
ARCHIVO_CSV = os.path.join(RESULTADOS, "tiempos.csv")

os.makedirs(RESULTADOS, exist_ok=True)

resultados = []

print("\n====================================")
print(" BENCHMARK DE DETECCIÓN DE BORDES")
print("====================================")

for planificador in PLANIFICADORES:
    for paralelismo in PARALELISMOS:
        for repeticion in range(1, REPETICIONES + 1):

            print(
                f"\nPlanificador: {planificador} | "
                f"Procesos: {paralelismo} | "
                f"Repetición: {repeticion}/{REPETICIONES}"
            )

            inicio = time.perf_counter()

            proceso = subprocess.run(
                [
                    "python3",
                    "src/detectar_bordes.py",
                    "--planificador", planificador,
                    "--paralelismo", str(paralelismo)
                ],
                capture_output=True,
                text=True
            )

            tiempo_ejecucion = time.perf_counter() - inicio

            if proceso.returncode != 0:
                print("ERROR durante la ejecución:")
                print(proceso.stderr)
                raise SystemExit("Benchmark detenido.")

            coincidencia = re.search(
                r"Tiempo total:\s*([0-9.]+)\s*segundos",
                proceso.stdout
            )

            if not coincidencia:
                print(proceso.stdout)
                raise SystemExit("No se encontró el tiempo total.")

            tiempo_programa = float(coincidencia.group(1))

            resultados.append({
                "planificador": planificador,
                "paralelismo": paralelismo,
                "repeticion": repeticion,
                "tiempo_segundos": tiempo_programa,
                "tiempo_ejecucion_externa": tiempo_ejecucion
            })

            print(f"Tiempo del programa: {tiempo_programa:.6f} segundos")

with open(ARCHIVO_CSV, "w", newline="", encoding="utf-8") as archivo:
    campos = [
        "planificador",
        "paralelismo",
        "repeticion",
        "tiempo_segundos",
        "tiempo_ejecucion_externa"
    ]

    escritor = csv.DictWriter(archivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(resultados)

print("\n====================================")
print(" BENCHMARK FINALIZADO")
print("====================================")
print(f"Total de ejecuciones: {len(resultados)}")
print(f"Archivo guardado: {ARCHIVO_CSV}")
