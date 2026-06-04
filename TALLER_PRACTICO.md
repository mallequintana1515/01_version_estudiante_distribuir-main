# Taller práctico - Actividad 2 Semana 12
## Práctica guiada en el entorno

Responde después de ejecutar el proyecto. No respondas solo con teoría: usa lo que observaste en VS Code, la terminal y los archivos generados.

---

## Parte A. Comprensión del proyecto

1. ¿Cuál es el problema que intenta resolver este proyecto?
R: El proyecto resuelve la necesidad de procesar datos diarios de una finca de forma automática para generar reportes, detectar errores y crear respaldos.

2. ¿Qué tarea repetitiva se automatiza?
R: Se automatiza la lectura del CSV, la validación de los datos, el cálculo de indicadores, la generación de reportes, la creación de respaldos y la producción de un dashboard.

3. ¿Qué archivo funciona como entrada principal?
R: El archivo de entrada principal es `data/produccion_finca.csv`.

4. ¿Qué carpetas contienen los resultados generados?
R: Los resultados se guardan en `outputs/reportes`, `outputs/respaldos`, `outputs/logs` y `outputs/dashboard`.

5. ¿Qué diferencia hay entre un reporte y un respaldo?
R: Un reporte presenta los resultados calculados y las alertas, mientras que un respaldo es una copia del archivo de datos original para protegerlo.

6. ¿Por qué el proyecto genera también un dashboard?
R: Porque el dashboard presenta los datos de forma visual, más fácil de entender para ver totales, alertas y comparaciones rápidamente.

7. ¿Qué papel cumple el archivo JSON generado?
R: El archivo JSON guarda los resultados en un formato estructurado que se puede revisar con programas o usar en otras aplicaciones.

8. ¿Por qué es importante guardar logs?
R: Es importante guardar logs para tener un registro de la ejecución, detectar fallos y revisar qué pasó si ocurre un error.

---

## Parte B. Análisis de ejecución

9. Escribe el comando que usaste para ejecutar el diagnóstico.
R: `python src/diagnostico_entorno.py`

10. Escribe el comando que usaste para ejecutar el proyecto principal.
R: `python src/main.py`

11. ¿Qué mensaje de la terminal te indicó que el proceso terminó correctamente?
R: "Validacion completada: no se encontraron errores en los datos." y luego la lista de archivos generados.

12. ¿Qué archivos nuevos aparecieron después de ejecutar el programa?
R: Un reporte TXT, un resumen JSON, un respaldo CSV y el dashboard HTML.

13. ¿Qué información contenía el reporte TXT?
R: Contenía el total semanal de leche, el promedio diario, la mayor y menor producción, el total de maíz, cantidades de alimento y lluvia, la tendencia y las alertas.

14. ¿Qué información se veía mejor en el dashboard?
R: Se veía mejor el total de leche, el promedio de leche, el total de maíz y las alertas, además de la tabla con cada registro.

15. ¿Qué evidencia demuestra que el respaldo se creó?
R: El archivo `outputs/respaldos/respaldo_produccion_finca_YYYY-MM-DD_HH-MM-SS.csv` apareció en la carpeta de respaldos.

---

## Parte C. Validación y errores

16. Ejecuta el proyecto con el archivo `produccion_finca_con_errores.csv`. ¿Qué problemas detectó el programa?
R: Detectó cinco problemas: leche negativa, fecha con formato inválido, leche no numérica, alimento vacío y responsable vacío.

17. ¿Qué puede pasar si un programa calcula resultados usando datos incorrectos?
R: Puede producir resultados falsos, tomar malas decisiones y generar reportes engañosos.

18. ¿Por qué un valor negativo en producción de leche no tiene sentido?
R: Porque no se puede producir menos de cero litros; es un dato inválido y refleja error de registro.

19. ¿Por qué una fecha mal escrita puede afectar el análisis?
R: Porque impide ordenar correctamente los datos y no se sabe a qué día corresponde el registro.

20. ¿Qué diferencia hay entre un error que detiene el programa y una advertencia?
R: Un error detiene el proceso o invalida el registro, mientras que una advertencia avisa de un posible problema sin detener la ejecución.

---

## Parte D. Relación con contexto real

21. ¿Cómo podría usarse este sistema en una tienda?
R: Podría usarse para generar reportes de ventas diarias, crear respaldos de inventario y mostrar un dashboard de productos vendidos.

22. ¿Cómo podría usarse en una institución educativa?
R: Podría usarse para registrar asistencia, calificaciones y generar reportes automáticos de notas y respaldo de los datos.

23. ¿Cómo podría usarse en una finca diferente?
R: Podría usarse para controlar otra producción como huevos, cosechas o máquinas, generando reportes y alertas específicas.

24. ¿Qué datos cambiarías si el sistema fuera para controlar inventario de una tienda?
R: Cambiaría datos a `producto`, `cantidad`, `precio`, `fecha`, `proveedor` y `responsable`.

25. ¿Qué reporte automático sería útil para un colegio?
R: Un reporte automático de asistencia por día o de promedio de calificaciones por materia.

---

## Parte E. Pensamiento técnico

26. Explica el flujo `entrada -> proceso -> salida` usando este proyecto.
R: Entrada: el archivo CSV con datos de la finca. Proceso: el programa lee el CSV, valida los datos, calcula totales y alertas, genera reportes y crea respaldos. Salida: reporte TXT, resumen JSON, respaldo CSV y dashboard HTML.

27. ¿Qué ventaja tiene dividir el código en varios archivos dentro de `src/finca_auto`?
R: Facilita entender y mantener el código, permite cambiar una parte sin afectar las otras y hace más claro qué hace cada módulo.

28. ¿Por qué es mejor guardar reportes con fecha y hora?
R: Para que cada reporte sea único, evitar sobreescrituras y poder revisar el historial de ejecuciones.

29. ¿Qué pasaría si todos los respaldos tuvieran el mismo nombre?
R: Se sobrescribirían unos con otros y se perdería el historial de versiones anteriores.

30. ¿Qué mejora técnica propondrías al proyecto?
R: Propondría agregar una nueva alerta personalizada o generar gráficos de tendencia en el dashboard para ver cambios de producción.

---

## Parte F. Conclusión

31. Escribe una conclusión de mínimo 8 líneas explicando qué aprendiste y cómo aplicarías este conocimiento en otro contexto.
R: Aprendí que un script puede automatizar tareas repetitivas y ahorrar tiempo. Vi cómo la validación de datos es clave para producir resultados confiables. Comprendí la importancia de generar respaldos para proteger la información original. También aprendí que un reporte ayuda a resumir datos complejos en información útil. El dashboard facilita ver la información de forma visual y comparar resultados. Esto se puede aplicar en otros contextos como tiendas o colegios para automatizar reportes y proteger datos. El proceso de validar, procesar y guardar resultados es útil para cualquier sistema que trabaje con datos. Por ejemplo, en una tienda se puede usar la misma idea para controlar inventarios y ventas.
