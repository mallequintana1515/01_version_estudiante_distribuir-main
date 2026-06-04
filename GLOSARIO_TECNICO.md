# Glosario técnico de la práctica

Completa este glosario con tus propias palabras. Puedes usar las definiciones base, pero debes agregar un ejemplo aplicado al proyecto.

| Término | Definición propia | Ejemplo aplicado |
|---|---|---|
| Script | Programa corto que realiza una tarea específica de manera automática. | Un archivo Python que lee `produccion_finca.csv`, valida datos y genera reportes. |
| Automatización | Hacer que un proceso se ejecute sin intervención manual constante. | Ejecutar `python src/main.py` para crear reportes y respaldos automáticamente. |
| Respaldo | Copia de seguridad de datos para guardarlos antes de cambiarlos. | Copiar el CSV original a `outputs/respaldos` con fecha y hora. |
| Reporte | Documento que resume los resultados obtenidos del análisis de datos. | Un archivo TXT que muestra totales, promedios y alertas de la finca. |
| CSV | Archivo de texto con datos separados por comas y filas. | `data/produccion_finca.csv` usado como entrada del programa. |
| JSON | Formato de texto estructurado para almacenar datos en forma de objetos. | `outputs/reportes/resumen_semanal_....json` con indicadores de producción. |
| Dashboard | Página visual que muestra los datos con tarjetas, tablas y gráficos. | `outputs/dashboard/index.html` con totales de leche, alertas y una tabla de registros. |
| Log | Archivo que registra eventos, errores y pasos del programa. | `outputs/logs/ejecucion_....log` donde se guarda si la ejecución fue correcta. |
| Validación | Comprobar que los datos sean correctos antes de usarlos. | Detectar fechas mal formateadas o números negativos en el CSV. |
| Error | Problema que impide procesar un dato o lo hace inválido. | Un campo `fecha` con formato incorrecto evita que la fila sea válida. |
| Advertencia | Mensaje que indica un posible problema sin detener el programa. | La alerta de leche baja cuando un día produce menos de 22 litros. |
| Terminal | Interfaz donde se escriben y ejecutan comandos. | La ventana donde se ejecuta `python src/main.py`. |
| Ruta | Dirección de un archivo o carpeta en el sistema. | `data/produccion_finca.csv` es la ruta del archivo de entrada. |
| Entrada | Información que recibe el programa para procesar. | El archivo CSV con registros diarios de la finca. |
| Salida | Resultado que produce el programa después del procesamiento. | El reporte TXT, el respaldo CSV y el dashboard HTML. |
| Depuración | Revisar y corregir problemas en el código o los datos. | Buscar por qué una fila del CSV no pasó la validación. |
| Indicador | Medida calculada que ayuda a entender los datos. | El promedio diario de litros de leche calculado por el script. |
| Evidencia | Prueba de que una acción se realizó correctamente. | Capturas de pantalla y archivos generados durante la práctica. |
| Bitácora | Registro escrito del proceso y las observaciones realizadas. | El documento `BITACORA_PLANTILLA.md` completado con resultados. |
| Reproducibilidad | Capacidad de obtener el mismo resultado al repetir el proceso. | Ejecutar `python src/main.py` varias veces con el mismo CSV y obtener el mismo reporte. |
