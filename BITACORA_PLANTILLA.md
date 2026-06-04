# Bitácora técnica - Semana 12
## Scripts, respaldos y reportes

## 1. Datos generales

- Nombre del estudiante: Mallerli Quintana, Yesica Velez, Doralba Franco
- Grupo: N/A
- Fecha: 2026-06-03
- Modalidad: Individual
- Nombre del compañero, si aplica: No aplica

---

## 2. Objetivo de la práctica

Escribe con tus propias palabras cuál fue el objetivo de esta actividad.

Respuesta:
El objetivo de esta práctica fue aprender a ejecutar scripts de Python que leen datos de un archivo CSV, validan la información, generan reportes, crean respaldos y presentan resultados en un dashboard visual.

---

## 3. Contexto del problema

Explica brevemente cuál era el problema de la finca y por qué se necesitaba automatizar el proceso.

Respuesta:
La finca necesitaba procesar información diaria de producción de leche, maíz y consumo de alimento. Era necesario automatizar el proceso para evitar errores humanos, detectar datos incorrectos, generar reportes rápidos y mantener respaldos de los archivos originales.

---

## 4. Exploración del proyecto

### 4.1 Carpetas identificadas

Escribe qué función cumple cada carpeta.

| Carpeta | Función |
|---|---|
| data | Contiene los archivos CSV con datos de entrada de la producción. |
| src | Contiene el código fuente del proyecto y los módulos de procesamiento. |
| docs | Contiene la documentación de la práctica y guías para el estudiante. |
| outputs/reportes | Guarda los reportes generados en formato TXT y JSON. |
| outputs/respaldos | Guarda los respaldos de los archivos CSV usados. |
| outputs/logs | Guarda los archivos de registro (logs) de cada ejecución. |
| outputs/dashboard | Guarda el dashboard HTML generado para visualizar datos. |

### 4.2 Captura del proyecto abierto en VS Code

Pega aquí la captura o indica el nombre del archivo de evidencia.

Respuesta:
Evidencia: captura del explorador de VS Code con el proyecto abierto.

---

## 5. Ejecución del diagnóstico

Comando utilizado:

```bash
python src/diagnostico_entorno.py
```

Resultado observado:
El diagnóstico verificó que el proyecto tiene las carpetas necesarias (`data`, `src`, `docs`, `outputs`, `ejercicios_estudiante`) y que el archivo `produccion_finca.csv` está presente.

Captura:
Evidencia: captura de la terminal mostrando el resultado del diagnóstico.

---

## 6. Ejecución del script principal

Comando utilizado:

```bash
python src/main.py
```

Mensajes observados en la terminal:
- SEMANA 12 - AUTOMATIZACION DE RESPALDOS Y REPORTES
- Archivo de datos: data/produccion_finca.csv
- Modo: normal
- Validacion completada: no se encontraron errores en los datos.
- Resultados generados: reporte TXT, resumen JSON, respaldo CSV y dashboard HTML.

Archivos generados:

| Archivo | Ubicación | Para qué sirve |
|---|---|---|
| reporte_semanal_2026-06-03_07-59-19.txt | outputs/reportes | Contiene el resumen de producción y alertas. |
| resumen_semanal_2026-06-03_07-59-19.json | outputs/reportes | Guarda los datos del reporte en formato JSON. |
| respaldo_produccion_finca_2026-06-03_07-59-19.csv | outputs/respaldos | Respalda el archivo CSV original usado. |

Captura de la terminal:
Evidencia: captura de la terminal con la ejecución del script principal.

---

## 7. Análisis del reporte

Nombre del reporte generado:
reporte_semanal_2026-06-03_07-59-19.txt

Ubicación:
outputs/reportes

Responde:

1. ¿Cuál fue el total semanal de leche?
R: 200.5 litros.
2. ¿Cuál fue el promedio diario de leche?
R: 28.64 litros.
3. ¿Qué día tuvo mayor producción?
R: El día con mayor producción lo indica el reporte según el campo `mayor_leche` (día con el mayor valor de leche, registrado en los datos válidos).
4. ¿Qué día tuvo menor producción?
R: El día con menor producción lo indica el reporte según el campo `menor_leche` (día con el menor valor de leche válido en los datos).
5. ¿Qué alertas aparecieron?
R: El reporte generó alertas de producción de leche o lluvia si algún registro superó los umbrales. En este caso se registraron 2 alertas.
6. ¿Qué decisión podría tomar la finca con ese reporte?
R: La finca podría usar el reporte para revisar la producción de leche, ajustar el uso de alimento, y atender alertas tempranas sobre lluvia o baja producción.

Captura del reporte:
Evidencia: captura del archivo de texto generado.

---

## 8. Análisis del respaldo

Nombre del respaldo generado:
respaldo_produccion_finca_2026-06-03_07-59-19.csv

Ubicación:
outputs/respaldos

Responde:

1. ¿Qué archivo fue respaldado?
R: Fue respaldado el archivo `produccion_finca.csv` usado para generar el reporte.
2. ¿Por qué el respaldo incluye fecha y hora?
R: Para evitar que un respaldo nuevo sobreescriba uno anterior y conservar un historial de versiones.
3. ¿Qué riesgo se reduce al crear respaldos?
R: Se reduce el riesgo de perder datos originales y poder recuperar la información en caso de error o cambio accidental.

Captura del respaldo:
Evidencia: captura de la carpeta `outputs/respaldos` mostrando el archivo generado.

---

## 9. Dashboard visual

Archivo abierto:

```text
outputs/dashboard/index.html
```

Responde:

1. ¿Qué información se entiende mejor en el dashboard?
R: Se entiende mejor el total de leche, el promedio diario, la cantidad de maíz y las alertas generadas.
2. ¿Qué ventaja tiene presentar resultados visualmente?
R: Permite interpretar rápidamente los datos, detectar tendencias y comparar valores sin leer todo el reporte de texto.
3. ¿Qué mejorarías del dashboard?
R: Mejoraría la visualización con más colores, gráficos de barras o líneas, y tarjetas que muestren más indicadores como gasto de alimento o porcentaje de registros con problemas.

Captura del dashboard:
Evidencia: captura del navegador mostrando `outputs/dashboard/index.html`.

---

## 10. Caso con errores

Comando utilizado:

```bash
python src/main.py --data data/produccion_finca_con_errores.csv
```

Errores o advertencias observadas:

| Fila | Problema encontrado | Por qué afecta el resultado |
|---|---|---|
| 3 | leche_litros -> No puede ser negativo | Afecta el cálculo total de leche y la confiabilidad del reporte. |
| 4 | fecha -> Formato invalido. Usa YYYY-MM-DD | Impide saber el día correcto del registro. |
| 5 | leche_litros -> Debe ser numerico | El valor no se puede procesar para el cálculo. |
| 6 | alimento_kg -> El valor esta vacio | No se conoce el consumo real de alimento. |
| 7 | responsable -> El responsable esta vacio | Falta información de quién registró el dato. |

Conclusión del análisis de errores:
Los errores en los datos reducen la cantidad de registros válidos y afectan la calidad del reporte. Es importante corregir o eliminar esos registros antes de analizar la producción.

---

## 11. Modificación de datos

Dato modificado:
Se comparó el análisis del archivo con errores con el archivo original sin errores.

Antes:
Se usó `produccion_finca_con_errores.csv` con 5 problemas de validación y solo 2 registros válidos.

Después:
Se usó `produccion_finca.csv` sin errores, con 7 registros válidos.

¿Qué cambió en el reporte?
R: El total semanal de leche aumentó de 45.5 a 200.5 litros, el promedio diario de 22.75 a 28.64 litros y el total de maíz de 70.0 a 267.0 kg.

¿Por qué cambió?
R: Cambió porque el archivo sin errores tiene más datos válidos y el programa procesa todos los registros confiables, lo que mejora los cálculos y el resultado final.

---

## 12. Reto de mejora

Describe la mejora que propusiste:
Propuse agregar una nueva columna `gasto_veterinario` al CSV para incluir los costos veterinarios en el reporte.

Explica por qué sería útil:
Sería útil para evaluar el gasto adicional en salud animal y comparar ese costo con la producción de leche y maíz.

Indica qué archivo modificaste o qué idea planteaste:
Modificaría `data/produccion_finca.csv` para agregar la nueva columna y actualizaría `src/lector_csv.py`, `src/analizador.py` y `src/reportes.py` para procesarla y mostrarla en el reporte.

---

## 13. Conclusión personal

Escribe una conclusión de mínimo 8 líneas donde expliques qué aprendiste sobre:

- Scripts.
- Automatización.
- Respaldos.
- Reportes.
- Validación de datos.
- Uso de VS Code.
- Aplicación en la vida real.

Conclusión:
Aprendí que los scripts permiten automatizar pasos que serían lentos y repetitivos si se hacen a mano. La automatización ayuda a generar reportes y respaldos de forma rápida y confiable. Los respaldos son fundamentales para proteger los datos originales y poder recuperar información si algo sale mal. Los reportes nos permiten resumir grandes cantidades de datos y tomar decisiones informadas. La validación de datos es esencial porque sin datos correctos los resultados pueden ser erróneos. Usar VS Code facilita abrir archivos, editar código y ver las salidas en la terminal. En la vida real, este proceso ayuda a una finca a gestionar mejor su producción, a detectar problemas tempranos y a mantener control sobre sus datos.
