
import pandas as pd
import matplotlib.pyplot as plt
import os

ARCHIVO = "resultados/tiempos.csv"
CARPETA = "resultados"

os.makedirs(CARPETA, exist_ok=True)

# Leer las 24 mediciones
df = pd.read_csv(ARCHIVO)

# Calcular el promedio de cada combinación
resumen = (
    df.groupby(["planificador", "paralelismo"])["tiempo_segundos"]
    .agg(["mean", "std", "min", "max"])
    .reset_index()
)

resumen.rename(columns={
    "mean": "tiempo_promedio",
    "std": "desviacion_estandar",
    "min": "tiempo_minimo",
    "max": "tiempo_maximo"
}, inplace=True)

# Calcular métricas para cada planificador
resumen["speedup"] = 0.0
resumen["eficiencia"] = 0.0
resumen["throughput"] = 0.0

for planificador in resumen["planificador"].unique():

    indices = resumen["planificador"] == planificador
    referencia = resumen.loc[
        indices & (resumen["paralelismo"] == 1),
        "tiempo_promedio"
    ].iloc[0]

    resumen.loc[indices, "speedup"] = (
        referencia / resumen.loc[indices, "tiempo_promedio"]
    )

    resumen.loc[indices, "eficiencia"] = (
        resumen.loc[indices, "speedup"] /
        resumen.loc[indices, "paralelismo"]
    ) * 100

    resumen.loc[indices, "throughput"] = (
        64 / resumen.loc[indices, "tiempo_promedio"]
    )

# Guardar tabla de resultados
resumen.to_csv(
    os.path.join(CARPETA, "resumen_rendimiento.csv"),
    index=False
)

print("\n===== RESUMEN DE RENDIMIENTO =====")
print(resumen.round(4).to_string(index=False))

# Gráfica de tiempo
for metrica, titulo, etiqueta in [
    ("tiempo_promedio", "Tiempo promedio", "Segundos"),
    ("speedup", "Speedup", "Speedup"),
    ("eficiencia", "Eficiencia paralela", "Eficiencia (%)"),
    ("throughput", "Throughput", "Imágenes por segundo")
]:

    plt.figure()

    for planificador in resumen["planificador"].unique():
        datos = resumen[resumen["planificador"] == planificador]

        plt.plot(
            datos["paralelismo"],
            datos[metrica],
            marker="o",
            label=planificador
        )

    plt.title(titulo)
    plt.xlabel("Número de procesos")
    plt.ylabel(etiqueta)
    plt.xticks([1, 2, 4, 8])
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    nombre = f"{metrica}.png"
    plt.savefig(os.path.join(CARPETA, nombre), dpi=150)
    plt.close()

print("\nGráficas y resumen guardados en resultados/")
