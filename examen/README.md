# Examen HPC: Detección de bordes en un clúster real

## 1. Descripción del proyecto

El proyecto implementa un sistema de detección de bordes en imágenes utilizando
OpenCV y el algoritmo Canny. Su ejecución se distribuye mediante Kubernetes
en un clúster de máquinas físicas.

El objetivo es analizar el rendimiento de la ejecución paralela en un clúster
real y compararlo con los resultados obtenidos en un entorno local y en kind.

## 2. Arquitectura del clúster

Se utiliza la ruta A: clúster formado por tres laptops con Linux.

### Nodo líder

- Equipo: HP ProBook 440 G5
- Sistema operativo: Ubuntu 24.04.5 LTS
- Procesador: Intel Core i7-8550U
- Arquitectura: x86_64
- CPU lógicas: 8
- Memoria RAM: 15.5 GiB
- Dirección IP: 192.168.1.106
- Servicio: k3s server
- Almacenamiento compartido: NFS
- Directorio compartido: /srv/datos

### Nodos trabajadores

Los datos de los dos nodos trabajadores se agregarán cuando estén
configurados y unidos al clúster.

| Dato | Trabajador 1 | Trabajador 2 |
|---|---|---|
| Equipo | Pendiente | Pendiente |
| Sistema operativo | Pendiente | Pendiente |
| Procesador | Pendiente | Pendiente |
| RAM | Pendiente | Pendiente |
| Dirección IP | Pendiente | Pendiente |

## 3. Almacenamiento compartido

El nodo líder proporciona almacenamiento mediante NFS.

Directorio compartido:

/srv/datos

Estructura prevista:

- /srv/datos/entrada
- /srv/datos/salida

Los nodos trabajadores deberán montar este recurso para acceder a las
imágenes y guardar los resultados.

## 4. Tecnologías utilizadas

- Python
- OpenCV
- Docker
- Kubernetes
- k3s
- NFS
- Git y GitHub
- GitHub Container Registry (GHCR)

## 5. Organización de los entregables

- scripts/: scripts de configuración y ejecución.
- kubernetes/: manifiestos PV, PVC y Jobs.
- evidencias/: capturas, registros y comprobaciones.
- resultados/: mediciones y gráficas del clúster real.
- documentacion/: diagramas y documentos complementarios.

## 6. Experimentos

Se evaluarán los planificadores block y lpt con diferentes niveles de
paralelismo: 1, 2, 4 y 8 procesos.

Se realizarán tres repeticiones por configuración.

Se compararán:

- Tiempo de ejecución.
- Speedup.
- Eficiencia paralela.
- Throughput en imágenes por segundo.
- Resultados de kind frente al clúster físico.
- Efectos de la comunicación de red y del almacenamiento NFS.

## 7. Estado de implementación

- [x] Nodo líder configurado con k3s.
- [x] Servidor NFS configurado.
- [x] Proyecto probado localmente.
- [x] Experimentos realizados en kind.
- [ ] Incorporar los dos nodos trabajadores físicos.
- [ ] Verificar el montaje NFS desde los trabajadores.
- [ ] Publicar la imagen multi-arquitectura en GHCR.
- [ ] Crear y vincular PV y PVC.
- [ ] Ejecutar el Job distribuido en el clúster físico.
- [ ] Realizar los experimentos y generar tiempos-cluster.csv.
- [ ] Comparar resultados y elaborar el informe.
- [ ] Realizar la prueba de falla de un nodo.

## 8. Repositorio

https://github.com/Andreaport3/Proyecto-HPC-de-detecci-n-de-bordes-en-un-cl-ster-real
