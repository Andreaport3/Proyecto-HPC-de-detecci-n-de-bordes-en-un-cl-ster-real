# Conclusiones del benchmark

En este proyecto se realizaron pruebas de rendimiento para comparar los planificadores **Block** y **LPT**, utilizando diferentes niveles de paralelismo: 1, 2, 4 y 8 procesos.

En las pruebas locales se observó que aumentar el paralelismo ayudó a reducir los tiempos de ejecución. El mejor resultado se obtuvo con el planificador Block y 8 procesos, con un tiempo promedio de 0.218 segundos.

En las pruebas realizadas con KIND también se observó una mejora al aumentar el paralelismo. Block obtuvo el mejor tiempo promedio con 8 procesos, registrando 37.10 segundos. Esto muestra que la distribución de tareas permitió aprovechar mejor los recursos disponibles en el clúster simulado.

También se observó que LPT presentó una variación importante en una de sus pruebas con paralelismo 1, alcanzando 292.31 segundos. Esta diferencia afectó su promedio, por lo que también se revisaron las medianas para tener una interpretación más equilibrada.

Es importante mencionar que los tiempos locales y los de KIND no se midieron de la misma manera. En KIND se incluye el tiempo de creación y ejecución de los trabajos de Kubernetes, por lo que no deben compararse directamente como si fueran mediciones equivalentes.

En conclusión, Block presentó el mejor rendimiento general en las pruebas realizadas. Además, se comprobó que aumentar el paralelismo puede mejorar el tiempo de procesamiento, aunque el beneficio no siempre crece en la misma proporción que el número de procesos.

Finalmente, estas pruebas se realizaron localmente y mediante un clúster simulado con KIND. Por lo tanto, todavía queda pendiente realizar pruebas en un clúster físico de tres equipos para conocer su comportamiento en condiciones reales.
