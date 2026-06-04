# Ejercicio 5 - Reto de mejora

## Objetivo

Proponer una mejora al sistema de automatización.

## Opciones de reto

Elige una:

### Opción A. Nueva alerta

Propón una alerta cuando la lluvia sea mayor a cierto valor.

### Opción B. Nueva columna

Agrega una columna al CSV, por ejemplo `gasto_veterinario`, y explica cómo debería incluirse en el reporte.

### Opción C. Mejora visual

Propón una mejora al dashboard, por ejemplo colores, tabla más clara o una nueva tarjeta.

### Opción D. Nuevo contexto

Adapta la idea del proyecto a una tienda, biblioteca o institución educativa.

## Entrega

Escribe:

1. Qué mejora elegiste.
2. Por qué es útil.
3. Qué archivo modificarías.
4. Qué resultado esperas obtener.
5. Qué dificultad podrías encontrar.

## Respuestas

1. Mejora elegida:
   - Opción B. Nueva columna `gasto_veterinario`.

2. Por qué es útil:
   - Permite registrar el gasto adicional en servicios veterinarios y comparar costos con la producción de leche y el alimento.
   - Ayuda a detectar cuándo el cuidado de los animales aumenta los costos y si se justifica por la salud del ganado.

3. Qué archivo modificarías:
   - `data/produccion_finca.csv` para agregar la columna `gasto_veterinario`.
   - `src/lector_csv.py` para leer la nueva columna.
   - `src/analizador.py` y `src/reportes.py` para incluir el cálculo y los resultados en el reporte.

4. Qué resultado esperas obtener:
   - Un reporte que muestre el total y el promedio de `gasto_veterinario`.
   - Una línea nueva en el resumen con el impacto financiero del veterinario.
   - Una posible alerta si el gasto supera un umbral razonable.

5. Qué dificultad podrías encontrar:
   - Actualizar todas las partes del código que procesan columnas del CSV.
   - Asegurar que el nuevo campo sea opcional o que el CSV sin la columna siga funcionando.
   - Ajustar la validación para que el valor de `gasto_veterinario` sea numérico y no negativo.

## Archivo opcional

Puedes abrir:

```text
ejercicios_estudiante/RETO_EDITABLE_ESTUDIANTE.py
```

Allí encontrarás un espacio para escribir una función de mejora.
