"""
Reto editable del estudiante
Semana 12 - Scripts, respaldos y reportes

Instrucción:
Lee esta función y completa una mejora sencilla.
No es obligatorio que sea perfecta. Lo importante es explicar la lógica.
"""


def generar_alerta_personalizada(registro):
    """
    Recibe un registro de producción y retorna una alerta si detecta una condición especial.

    Ideas:
    - Si la lluvia es muy alta, retornar una alerta.
    - Si la leche es muy baja, retornar una alerta.
    - Si el maíz cosechado es cero, retornar una alerta.

    Parámetro:
        registro: diccionario con datos de un día.

    Retorna:
        texto con alerta o None si no hay alerta.
    """

    # 1. Lee los valores del registro.
    lluvia = registro.get("lluvia_mm")
    leche = registro.get("leche_litros")
    maiz = registro.get("maiz_kg")

    # 2. Crea condiciones simples de alerta.
    if lluvia is not None and lluvia > 80:
        return f"Alerta: lluvia muy alta ({lluvia} mm) - puede generar inundaciones."

    if leche is not None and leche < 10:
        return f"Alerta: producción de leche muy baja ({leche} litros) - revisar el estado del ganado."

    if maiz is not None and maiz == 0:
        return "Alerta: maíz cosechado es cero - verificar si hubo problema en el cultivo."

    # 4. Si no hay nada raro, no retorna alerta.
    return None


# Ejemplo de prueba manual
if __name__ == "__main__":
    ejemplo = {
        "fecha": "2026-05-20",
        "leche_litros": 18,
        "maiz_kg": 30,
        "lluvia_mm": 65,
    }

    alerta = generar_alerta_personalizada(ejemplo)
    print("Alerta generada:", alerta)
