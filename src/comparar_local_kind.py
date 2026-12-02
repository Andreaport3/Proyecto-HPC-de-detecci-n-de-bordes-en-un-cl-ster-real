import pandas as pd
import os

CARPETA = "resultados"
os.makedirs(CARPETA, exist_ok=True)

# Cargar mediciones originales
local = pd.read_csv(f"{CARPETA}/tiempos.csv")
kind = pd.read_csv(f"{CARPETA}/tiempos-kind.csv")

# Preparar datos locales
local_resumen = (
    local.groupby(["planificador", "paralelismo"])["tiempo_segundos"]
    .agg(["mean", "std", "median", "min", "max"])
    .reset_index()
)

local_resumen["entorno"] = "Local"
local_resumen["imagenes"] = 64

# Preparar datos de KIND
kind_resumen = (
    kind.groupby(["planificador", "paralelismo"])["tiempo_segundos"]
    .agg(["mean", "std", "median", "min", "max"])
    .reset_index()
)

kind_resumen["entorno"] = "KIND"
kind_resumen["imagenes"] = 64

# Unir los resultados
comparacion = pd.concat(
    [local_resumen, kind_resumen],
    ignore_index=True
)

comparacion.rename(columns={
    "mean": "tiempo_promedio",
    "std": "desviacion_estandar",
    "median": "tiempo_mediano",
    "min": "tiempo_minimo",
    "max": "tiempo_maximo"
}, inplace=True)

# Calcular speedup, eficiencia y throughput
comparacion["speedup"] = 0.0
comparacion["eficiencia"] = 0.0
comparacion["throughput"] = (
    comparacion["imagenes"] / comparacion["tiempo_promedio"]
)

for entorno in comparacion["entorno"].unique():
    for planificador in comparacion["planificador"].unique():

        filtro = (
            (comparacion["entorno"] == entorno) &
            (comparacion["planificador"] == planificador)
        )

        referencia = comparacion.loc[
            filtro & (comparacion["paralelismo"] == 1),
            "tiempo_promedio"
        ].iloc[0]

        comparacion.loc[filtro, "speedup"] = (
            referencia /
            comparacion.loc[filtro, "tiempo_promedio"]
        )

        comparacion.loc[filtro, "eficiencia"] = (
            comparacion.loc[filtro, "speedup"] /
            comparacion.loc[filtro, "paralelismo"]
        ) * 100

# Guardar comparación
comparacion.to_csv(
    f"{CARPETA}/comparacion_local_kind.csv",
    index=False
)

print("\n===== COMPARACIÓN LOCAL Y KIND =====")
print(comparacion.round(4).to_string(index=False))

print("\nArchivo guardado en resultados/comparacion_local_kind.csv")
