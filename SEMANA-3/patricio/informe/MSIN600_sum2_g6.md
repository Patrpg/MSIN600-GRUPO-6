# Preparación de datos para el seguimiento de la primera tarea

Caso 6 · Reprobación y abandono temprano de estudiantes

MSIN600 · Introducción a la Ciencia de Datos · Sumativa 2

Grupo 6 · Cristian Peña, Miguel Godoy, Patricio Pino, Sebastian Neira y Vicente Machado

Docente · David Alberto Araya Galvez

## Introducción

El equipo académico necesita conocer la participación temprana para orientar el apoyo voluntario. Construimos una fila por matrícula al cierre de la primera TMA de cada edición. Dos señales resumen la evidencia disponible: la entrega al vencimiento y los días con actividad registrada. Usamos todas las ediciones para conservar tanto las matrículas activas como las que apenas dejan registros. El resultado final queda disponible para comparaciones posteriores.

## Fuentes y granularidad

Los archivos del caso adaptan OULAD (The Open University, s. f.). El diccionario distingue cursos por edición, fichas y movimientos administrativos por matrícula, evaluaciones y entregas, recursos e interacciones por día. Interpretamos el signo de interrogación como dato ausente.

| Fuente | Filas originales | Copias exactas | Filas retenidas | Celdas ausentes retenidas |
| --- | --- | --- | --- | --- |
| courses | 12 | 0 | 12 | 0 |
| studentInfo | 21993 | 50 | 21943 | 967 |
| studentRegistration | 21983 | 40 | 21943 | 15016 |
| assessments | 133 | 4 | 129 | 9 |
| studentAssessment | 128771 | 60 | 128711 | 268 |
| vle | 4849 | 20 | 4829 | 7700 |
| studentVle | 3375713 | 219656 | 3375713 | 150 |

## Limpieza y transformación

Retiramos copias exactas de las tablas con identificadores únicos. En interacciones se conserva cada registro porque la repetición puede corresponder a actividad real. Convertimos días con prefijo textual y conservamos fechas negativas, posibles antes del inicio del curso. Aplicamos los dominios del diccionario a notas, pesos, conteos e intentos. Los créditos y clics extremos se conservan para revisión porque el diccionario no establece un máximo.

| Campo | Condición | Antes | Después |
| --- | --- | --- | --- |
| registro.date_registration | Prefijo day | 100 | 0 |
| registro.date_unregistration | Prefijo day | 80 | 0 |
| calendario.date | Prefijo day | 12 | 0 |
| entregas.date_submitted | Prefijo day | 100 | 0 |
| actividad.date | Prefijo day | 150 | 0 |
| score | Fuera de dominio | 40 | 0 |
| weight | Fuera de dominio | 4 | 0 |
| num_of_prev_attempts | Fuera de dominio | 30 | 0 |
| sum_click | Fuera de dominio | 60 | 0 |
| gender | Formato no uniforme | 60 | 0 |
| imd_band | Formato no uniforme | 2436 | 0 |

## Integración y corte temporal

La ficha define el universo. Se conservan las matrículas aunque falte una fuente secundaria. Una unión externa de claves distintas permite contar claves presentes solo a un lado. Las entregas se vinculan por evaluación y estudiante. Elegimos la TMA de menor vencimiento en cada edición y comprobamos que el hito sea único.

## Estado de la primera tarea

La ventana incluye el día del vencimiento. Un alta desconocida, un alta posterior o una baja hasta ese día impiden interpretar la entrega como señal comparable. Una baja sin fecha significa que no consta una baja fechada. La regla utiliza únicamente fechas observables al corte. Separamos el reconocimiento de otra edición y los envíos anteriores al alta.

| estado_tma | Matrículas |
| --- | --- |
| Entregada | 14829 |
| Baja al corte | 3350 |
| Pendiente | 3276 |
| Transferida | 403 |
| Alta desconocida | 65 |
| Alta posterior | 20 |

## Días de actividad y exportación

Un día activo requiere al menos un registro con clics positivos en la ventana de matrícula. Un recurso ausente del catálogo sigue aportando evidencia de interacción. Contar días distintos evita que filas repetidas o un volumen extremo de clics inflen esta medida. Cero significa que no encontramos actividad positiva registrada en la ventana. Una ventana indeterminada o fuera de alcance queda sin valor.

| Unión | Entrada | Salida | Claves solo izq. | Claves solo der. |
| --- | --- | --- | --- | --- |
| Curso y primera TMA | 12 | 12 | 0 | 0 |
| Ficha y registro | 21943 | 21943 | 0 | 0 |
| Matrícula y edición | 21943 | 21943 | 0 | 0 |
| Matrícula y primera entrega | 21943 | 21943 | 4869 | 0 |
| Actividad y catálogo | 3375713 | 3375713 | 0 | 1417 |
| Actividad y matrícula | 3375713 | 3375713 | 0 | 2543 |
| Matrícula y días observados | 21943 | 21943 | 4124 | 0 |

## Resultados y conclusiones

La tabla siguiente resume la evidencia de participación para las matrículas con estado de entrega comparable. El denominador de cada fila corresponde a ese estado. Una asociación con la actividad registrada puede orientar la revisión del equipo académico. Una intervención requiere conocer las circunstancias de la persona.

| estado_tma | matriculas | mediana_dias | sin_actividad |
| --- | --- | --- | --- |
| Entregada | 14829 | 13.0 | 78 |
| Pendiente | 3276 | 4.0 | 549 |

21.943 matrículas en 12 ediciones.

De las 18.105 matrículas con estado de entrega comparable, 3.276 (18,1 %) tenían la tarea pendiente al vencimiento. La mediana fue de cuatro días activos entre las pendientes y trece entre las entregadas. Hay 78 entregas sin actividad positiva registrada: una ausencia de clics, por sí sola, ofrece evidencia insuficiente para decidir quién requiere apoyo.

La matrícula conserva su contexto aunque falte actividad o información administrativa. Los días activos describen el uso observado de la plataforma. El estudio fuera de ella, las incidencias de registro y los reconocimientos con fecha desconocida limitan su interpretación. La categoría pendiente describe la ausencia de una entrega observable al corte. La identificación de causas de abandono requiere evidencia adicional.

Las dos ejecuciones desde kernels limpios produjeron el mismo CSV de 21.943 matrículas en 12 ediciones. La diferencia respecto del universo comparable de la semana 2 se debe al uso de información disponible al vencimiento: un retiro o un envío conocido después del corte no se utiliza para excluir matrículas retrospectivamente.

## Referencias

MSIN600. (s. f.-a). *Caso 6: Reprobación y abandono temprano de estudiantes* [Caso de estudio].

MSIN600. (s. f.-b). *Diccionario de datos: Continuidad de estudiantes en cursos en línea* [Material de curso].

MSIN600. (s. f.-c). *Informe sobre pipeline reproducible de preparación de datos* [Instrucciones de la evaluación sumativa 2].

The Open University. (s. f.). *Open University Learning Analytics Dataset* [Conjunto de datos]. https://research.open.ac.uk/ku/oulad/
