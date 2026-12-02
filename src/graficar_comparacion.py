import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("resultados", exist_ok=True)

df = pd.read_csv("resultados/comparacion_local_kind.csv")

# 1. Gráfica de tiempos locales
local = df[df["entorno"] == "Local"]

plt.figure(figsize=(8, 5))

for planificador in ["block", "lpt"]:
    datos = local[local["planificador"] == planificador]
    plt.plot(
        datos["paralelismo"],
        datos["tiempo_promedio"],
        marker="o",
        label=planificador
    )

plt.title("Tiempo promedio de ejecución local")
plt.xlabel("Número de procesos")
plt.ylabel("Tiempo (segundos)")
plt.xticks([1, 2, 4, 8])
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("resultados/comparacion_tiempo_local.png", dpi=150)
plt.close()

# 2. Gráfica de tiempos KIND
kind = df[df["entorno"] == "KIND"]

plt.figure(figsize=(8, 5))

for planificador in ["block", "lpt"]:
    datos = kind[kind["planificador"] == planificador]
    plt.plot(
        datos["paralelismo"],
        datos["tiempo_promedio"],
        marker="o",
        label=planificador
    )

plt.title("Tiempo promedio de ejecución en KIND")
plt.xlabel("Número de procesos")
plt.ylabel("Tiempo total (segundos)")
plt.xticks([1, 2, 4, 8])
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("resultados/comparacion_tiempo_kind.png", dpi=150)
plt.close()

# 3. Speedup calculado con la mediana
df["speedup_mediana"] = 0.0

for entorno in df["entorno"].unique():
    for planificador in df["planificador"].unique():

        filtro = (
            (df["entorno"] == entorno) &
            (df["planificador"] == planificador)
        )

        referencia = df.loc[
            filtro & (df["paralelismo"] == 1),
            "tiempo_mediano"
        ].iloc[0]

        df.loc[filtro, "speedup_mediana"] = (
            referencia / df.loc[filtro, "tiempo_mediano"]
        )

plt.figure(figsize=(8, 5))

for entorno in ["Local", "KIND"]:
    for planificador in ["block", "lpt"]:
        datos = df[
            (df["entorno"] == entorno) &
            (df["planificador"] == planificador)
        ]

        plt.plot(
            datos["paralelismo"],
            datos["speedup_mediana"],
            marker="o",
            label=f"{entorno} - {planificador}"
        )

plt.title("Speedup basado en la mediana")
plt.xlabel("Número de procesos")
plt.ylabel("Speedup")
plt.xticks([1, 2, 4, 8])
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("resultados/comparacion_speedup.png", dpi=150)
plt.close()

print("Gráficas generadas correctamente:")
print("- comparacion_tiempo_local.png")
print("- comparacion_tiempo_kind.png")
print("- comparacion_speedup.png")
