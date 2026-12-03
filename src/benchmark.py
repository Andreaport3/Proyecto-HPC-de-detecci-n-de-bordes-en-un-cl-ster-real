import subprocess
import csv
import re
import time
import os
import sys

PLANIFICADORES = ["block", "lpt"]
PARALELISMOS = [1, 2, 4, 8]
REPETICIONES = 3

RESULTADOS = "resultados"
ARCHIVO_CSV = os.path.join(RESULTADOS, "tiempos-aws.csv")

os.makedirs(RESULTADOS, exist_ok=True)

resultados = []

print("\n====================================")
print(" BENCHMARK HPC - AWS")
print("====================================")
print("Python utilizado:", sys.executable)
print("Version:", sys.version.split()[0])

for planificador in PLANIFICADORES:
    for paralelismo in PARALELISMOS:
        for repeticion in range(1, REPETICIONES + 1):

            print(
                f"\nPlanificador: {planificador} | "
                f"Procesos: {paralelismo} | "
                f"Repeticion: {repeticion}/{REPETICIONES}"
            )

            inicio = time.perf_counter()

            proceso = subprocess.run(
                [
                    sys.executable,
                    "src/detectar_bordes.py",
                    "--planificador", planificador,
                    "--paralelismo", str(paralelismo)
                ],
                capture_output=True,
                text=True
            )

            tiempo_ejecucion = time.perf_counter() - inicio

            if proceso.returncode != 0:
                print("ERROR durante la ejecucion:")
                print(proceso.stderr)
                raise SystemExit("Benchmark detenido.")

            coincidencia = re.search(
                r"Tiempo total:\s*([0-9.]+)\s*segundos",
                proceso.stdout
            )

            if not coincidencia:
                print(proceso.stdout)
                raise SystemExit("No se encontro el tiempo total.")

            tiempo_programa = float(coincidencia.group(1))

            resultados.append({
                "planificador": planificador,
                "paralelismo": paralelismo,
                "repeticion": repeticion,
                "tiempo_segundos": tiempo_programa,
                "tiempo_ejecucion_externa": tiempo_ejecucion
            })

            print(f"Tiempo del programa: {tiempo_programa:.6f} segundos")
            print(f"Tiempo externo: {tiempo_ejecucion:.6f} segundos")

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
print("Total de ejecuciones:", len(resultados))
print("Archivo guardado:", ARCHIVO_CSV)
