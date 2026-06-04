# Ejercicio 4 - Modificar datos y comparar resultados

## Objetivo

Observar cómo los cambios en los datos de entrada afectan los resultados.

## Instrucciones

1. Abre `data/produccion_finca.csv`.
2. Cambia un valor de `leche_litros`.
3. Guarda el archivo.
4. Ejecuta:

```bash
python src/main.py
```

5. Compara el nuevo reporte con el anterior.

## Preguntas

1. ¿Qué dato modificaste?
2. ¿Cuál era el valor anterior?
3. ¿Cuál fue el nuevo valor?
4. ¿Qué cambió en el reporte?
5. ¿Por qué cambió?
6. ¿Qué demuestra esto sobre entrada y salida?

## Respuestas

1. El dato que se modificó fue el archivo de datos completo: pasamos de usar `produccion_finca_con_errores.csv` a `produccion_finca.csv` (el archivo original sin errores).

2. El valor anterior (con errores):
   - Registros válidos: 2
   - Problemas detectados: 5
   - Total leche: 45.5 litros
   - Promedio diario leche: 22.75 litros
   - Total maíz: 70.0 kg

3. El nuevo valor (archivo original):
   - Registros válidos: 7
   - Problemas detectados: 0
   - Total leche: 200.5 litros
   - Promedio diario leche: 28.64 litros
   - Total maíz: 267.0 kg

4. Los cambios en el reporte fueron:
   - Aumentó 5 registros válidos (de 2 a 7)
   - Desaparecieron 5 problemas de validación
   - El total de leche aumentó 155 litros (de 45.5 a 200.5)
   - El promedio diario de leche cambió de 22.75 a 28.64 litros
   - El total de maíz aumentó 197 kg (de 70.0 a 267.0)
   - Las alertas pasaron de 1 a 2

5. Cambió porque los datos de entrada son diferentes:
   - El archivo con errores tenía datos inválidos (negativos, vacíos, mal formateados).
   - El programa solo procesa registros válidos.
   - Con más datos válidos disponibles, los cálculos incluyen más información.
   - Los promedios y totales se recalculan automáticamente en función de los datos que entran.

6. Esto demuestra que:
   - La calidad de la entrada determina la calidad de la salida ("garbage in, garbage out").
   - Pequeños cambios en los datos producen cambios significativos en los resultados.
   - El programa es sensible a los datos: si varían los insumos, varían los reportes.
   - Por eso es crítica la validación de datos antes de generar reportes.
   - Existe una relación directa: entrada → proceso → salida.
