# Ejercicio 2 - Ejecutar y observar

## Objetivo

Ejecutar el script principal y observar las salidas generadas.

## Comandos

```bash
python src/diagnostico_entorno.py
```

```bash
python src/main.py
```

## Preguntas

1. ¿Qué mensaje mostró el diagnóstico?
2. ¿Qué mensaje mostró el script principal al terminar?
3. ¿Qué archivos nuevos se generaron?
4. ¿Dónde se guardó el reporte?
5. ¿Dónde se guardó el respaldo?
6. ¿Qué información aparece en el dashboard?

## Respuestas

1. El diagnóstico mostró: "DIAGNOSTICO DEL ENTORNO - SEMANA 12" con verificación de Python 3.13.13, Windows 11, y confirmación de que todas las carpetas (data, src, docs, outputs, ejercicios_estudiante) están OK.

2. El script principal al terminar mostró: "SEMANA 12 - AUTOMATIZACION DE RESPALDOS Y REPORTES" con un resumen indicando que no se encontraron errores en los datos, registros válidos: 7, problemas: 0.

3. Los archivos nuevos generados fueron:
   - Reporte TXT: `reporte_semanal_2026-06-03_07-48-17.txt`
   - Resumen JSON: `resumen_semanal_2026-06-03_07-48-17.json`
   - Respaldo CSV: `respaldo_produccion_finca_2026-06-03_07-48-17.csv`
   - Dashboard HTML: `index.html`

4. El reporte se guardó en: `outputs/reportes/`

5. El respaldo se guardó en: `outputs/respaldos/`

6. El dashboard muestra la siguiente información:
   - Registros válidos: 7
   - Problemas detectados: 0
   - Total leche: 169.5 litros
   - Promedio diario de leche: 24.21 litros
   - Total maíz: 267.0 kg
   - Alertas: 1

## Evidencia

Toma capturas de:

- Terminal.
- Reporte generado.
- Respaldo generado.
- Dashboard.
