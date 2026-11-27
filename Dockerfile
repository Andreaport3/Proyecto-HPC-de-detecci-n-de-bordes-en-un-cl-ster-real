FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    libglib2.0-0 \
    libgl1 \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir numpy==1.26.4 opencv-python-headless==4.10.0.84

WORKDIR /app

COPY src/ /app/src/
COPY dataset/imagenes/ /app/dataset/imagenes/

ENV ENTRADA=/app/dataset/imagenes
ENV SALIDA=/data/salida
ENV RESULTADOS=/data/resultados

CMD ["python", "/app/src/detectar_bordes.py"]
