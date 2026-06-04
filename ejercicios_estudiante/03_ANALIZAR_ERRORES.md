# Ejercicio 3 - Analizar errores

## Objetivo

Comprender la importancia de validar datos antes de generar reportes.

## Comando

```bash
python src/main.py --data data/produccion_finca_con_errores.csv
```

## Preguntas

1. ¿Qué errores o advertencias se detectaron?
2. ¿Qué fila tuvo problemas?
3. ¿Qué campo estaba incorrecto?
4. ¿El programa continuó o se detuvo?
5. ¿Por qué no se deben ignorar los datos incorrectos?

## Respuestas

1. Se detectaron 5 problemas de validación:
   - Fila 3: leche_litros → No puede ser negativo
   - Fila 4: fecha → Formato inválido (debe ser YYYY-MM-DD)
   - Fila 5: leche_litros → Debe ser numérico
   - Fila 6: alimento_kg → El valor está vacío
   - Fila 7: responsable → El responsable está vacío

2. Las filas con problemas fueron: 3, 4, 5, 6, y 7.

3. Los campos incorrectos fueron:
   - `leche_litros` (negativos o no numéricos)
   - `fecha` (formato inválido)
   - `alimento_kg` (vacío)
   - `responsable` (vacío)

4. El programa continuó ejecutándose. No se detuvo, pero registró 2 registros válidos y 5 con problemas. Generó reportes con solo los datos válidos.

5. No se deben ignorar los datos incorrectos porque:
   - Comprometen la fiabilidad de los reportes.
   - Llevan a decisiones incorrectas basadas en información falsa.
   - Pueden causar pérdidas económicas en la finca.
   - Es importante detectarlos temprano para corregirlos.

## Análisis

Un dato incorrecto podría afectar una decisión real de la siguiente manera:
- Si el campo `leche_litros` fuera negativo y no se detectara, el reporte mostraría una producción falsa, haciendo pensar que la finca está perdiendo leche.
- Si la `fecha` fuera inválida, no se sabría cuándo ocurrió el evento, complicando el seguimiento temporal.
- Si `alimento_kg` estuviera vacío, no se conocería el gasto en alimentación y el cálculo de rentabilidad sería incorrecto.
- Basándose en estos datos erróneos, el agricultor podría tomar decisiones equivocadas como comprar más alimento innecesariamente o cambiar de proveedor.
