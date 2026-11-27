#!/bin/bash

set -e

CONTEXTO="kind-deteccion-bordes"
IMAGEN="deteccion-bordes:v3"
TOTAL_TAREAS=16

mkdir -p resultados evidencias/kind/benchmark

CSV="resultados/tiempos-kind.csv"

echo "planificador,paralelismo,repeticion,tareas,imagenes,tiempo_segundos,throughput" > "$CSV"

for planificador in block lpt; do
    for paralelismo in 1 2 4 8; do
        for repeticion in 1 2 3; do

            NOMBRE="kind-${planificador}-p${paralelismo}-r${repeticion}"

            echo ""
            echo "======================================"
            echo "Prueba: $NOMBRE"
            echo "======================================"

            kubectl --context "$CONTEXTO" delete job "$NOMBRE" \
                --ignore-not-found=true --wait=true

            sed \
                -e "s/name: deteccion-block-p2/name: ${NOMBRE}/" \
                -e "s/parallelism: 2/parallelism: ${paralelismo}/" \
                -e "s/            - \"1\"/            - \"${paralelismo}\"/" \
                -e "s/\"block\"/\"${planificador}\"/" \
                kubernetes/job-kind.yaml \
                > "/tmp/${NOMBRE}.yaml"

            INICIO=$(date +%s.%N)

            kubectl --context "$CONTEXTO" apply -f "/tmp/${NOMBRE}.yaml"

            kubectl --context "$CONTEXTO" wait \
                --for=condition=complete \
                "job/${NOMBRE}" \
                --timeout=600s

            FIN=$(date +%s.%N)

            TIEMPO=$(python -c "print(round($FIN - $INICIO, 6))")
            THROUGHPUT=$(python -c "print(round(64 / $TIEMPO, 6))")

            echo "${planificador},${paralelismo},${repeticion},${TOTAL_TAREAS},64,${TIEMPO},${THROUGHPUT}" >> "$CSV"

            kubectl --context "$CONTEXTO" logs \
                -l "batch.kubernetes.io/job-name=${NOMBRE}" \
                --all-containers=true \
                --prefix=true \
                --max-log-requests=16 \
                > "evidencias/kind/benchmark/${NOMBRE}.txt"

            echo "Tiempo: ${TIEMPO} segundos"
            echo "Throughput: ${THROUGHPUT} imágenes/segundo"

        done
    done
done

echo ""
echo "BENCHMARK FINALIZADO"
echo "Resultados guardados en: $CSV"
