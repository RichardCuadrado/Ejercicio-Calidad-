def calcular_costo_envio(peso: float, destino: str, prioridad: str) -> int:
    """Calcula el costo de envío según reglas de negocio.

    Reglas:
    - Base: 5000
    - Por peso:
        0 < peso <= 5      -> + 2000 * peso
        5 < peso <= 20     -> + 1500 * peso
        peso > 20          -> + 1200 * peso
    - Destino:
        'nacional'         -> sin recargo
        'internacional'    -> +25% sobre el subtotal
    - Prioridad:
        'estandar'         -> sin recargo
        'express'          -> +15% sobre el subtotal
    - Redondeo al entero más cercano al final.

    Validaciones:
    - peso <= 0 o no numérico -> ValueError
    - destino no válido -> ValueError
    - prioridad no válida -> ValueError
    """
    # Validaciones
    if not isinstance(peso, (int, float)) or peso <= 0:
        raise ValueError("El peso debe ser un número positivo")

    if destino not in ("nacional", "internacional"):
        raise ValueError("Destino no válido")

    if prioridad not in ("estandar", "express"):
        raise ValueError("Prioridad no válida")

    # Base
    costo = 5000

    # Por peso
    if peso <= 5:
        costo += 2000 * peso
    elif peso <= 20:
        costo += 1500 * peso
    else:
        costo += 1200 * peso

    # Recargo por destino
    if destino == "internacional":
        costo *= 1.25

    # Recargo por prioridad
    if prioridad == "express":
        costo *= 1.15

    # Redondeo al entero más cercano
    return round(costo)
