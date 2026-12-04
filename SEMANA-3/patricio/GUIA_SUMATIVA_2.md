# Sumativa 2 · Semana 3 · Caso 6

## Qué preparar

El equipo académico quiere reconocer dificultades a tiempo para ofrecer apoyo voluntario. La segunda sumativa corresponde a la preparación de datos de CRISP-DM. El producto analítico será una tabla con una fila por matrícula al vencimiento de la primera tarea calificada por tutor (TMA) de su edición. El resultado final se conservará para estudiar asociaciones retrospectivas.

Las fuentes locales son [la pauta](MSIN600_Instrucciones_Sumativa%202.pdf), [el caso](Caso%20de%20estudio.pdf) y [el diccionario](Diccionario%20de%20datos.pdf). Los siete CSV originales están en [DATOS](../../DATOS/). Se usará el conjunto completo para conservar las doce ediciones y las matrículas con poca actividad.

## Ruta de trabajo

| Criterio | Decisión que debe explicar el grupo | Evidencia que debe quedar |
|---|---|---|
| C1 · Selección | Distinguir errores de dominio, formatos recuperables, ausencias y extremos posibles. Explicar por qué se conservan días negativos y bajas sin fecha. | Inventario y reglas por campo. |
| C2 · Limpieza | Normalizar días relativos y categorías, revisar rangos y retirar copias exactas en tablas con clave única. Conservar las interacciones repetidas y contar días distintos. | Conteos antes y después, modificaciones y controles. |
| C3 · Integración | Identificar la matrícula por módulo, presentación y estudiante. Unir calendario con curso, entrega con evaluación y recurso con edición. Resumir actividad antes de unirla a la matrícula. | Cardinalidad, filas de entrada y salida, claves sin par y unicidad final. |
| C4 · Variables | Definir el estado de la primera TMA y los días de actividad observable desde el alta hasta el vencimiento inclusive. Diferenciar cero días observados de una ventana indeterminada. | Reglas, unidades, categorías y comprobaciones contra la ventana. |
| C5 · Pipeline | Partir de los originales, ordenar el resultado y exportar el CSV. | Dos ejecuciones completas con el mismo SHA-256. |
| Presentación | Explicar qué registros se pueden interpretar y qué límites tienen las señales para ofrecer apoyo. | Portada, introducción, desarrollo, conclusiones y bibliografía APA 7. |

## De la plantilla a la entrega

1. Abrir la planilla de trabajo y recorrer sus consignas en orden. Completar cada bloque con código, evidencia e interpretación.
2. Para reproducir la solución, iniciar Jupyter con Python, pandas y NumPy y abrir `MSIN600_sum2_g6.ipynb` desde esta carpeta. Reiniciar el kernel y ejecutar todas las celdas. El notebook lee los siete CSV por ruta relativa y guarda `MSIN600_sum2_g6_preparado.csv` en esta carpeta.
3. Revisar el informe `MSIN600_sum2_g6.pdf` generado con el contenido del notebook. La pauta pide Arial 12, interlineado 1,5 y hasta diez páginas de cuerpo, sin portada, referencias ni anexos.
4. Un integrante entrega en Canvas el notebook final, el PDF y el CSV preparado, más auxiliares si se utilizan. La pauta indica el martes de la semana correspondiente hasta las 23:59. Confirmar el plazo en Canvas.
