TIPOS = ["T", "H", "V", "W"]

# =========================================
# HEURÍSTICA
# =========================================

def heuristica(asignados, usadas, tipos, proveedores):

    restantes = [
        tipo for tipo in tipos
        if tipo not in [a["tipo"] for a in asignados]
    ]

    suma = 0

    for tipo in restantes:

        posibles = [
            p[tipo]
            for p in proveedores
            if p["empresa"] not in usadas
        ]

        if posibles:
            suma += min(posibles)

    return suma

# =========================================
# ALGORITMO A*
# =========================================

def algoritmo_a_estrella(tipos, proveedores):

    mejor_costo = float("inf")

    mejor_asignacion = []

    nodos = []

    def buscar(indice, asignados, usadas, costo_actual):

        nonlocal mejor_costo
        nonlocal mejor_asignacion

        if indice >= len(tipos):

            if costo_actual < mejor_costo:

                mejor_costo = costo_actual

                mejor_asignacion = asignados.copy()

            return

        tipo_actual = tipos[indice]

        for empresa in proveedores:

            if empresa["empresa"] not in usadas:

                costo = empresa[tipo_actual]

                g = costo_actual + costo

                h = heuristica(
    asignados + [{
        "tipo": tipo_actual
    }],
    usadas + [empresa["empresa"]],
    tipos,
    proveedores
)

                f = g + h

                nodos.append({
                    "tipo": tipo_actual,
                    "empresa": empresa["empresa"],
                    "g": g,
                    "h": h,
                    "f": f
                })

                if f >= mejor_costo:
                    continue

                nuevo = {
                    "tipo": tipo_actual,
                    "empresa": empresa["empresa"],
                    "costo": costo
                }

                buscar(
                    indice + 1,
                    asignados + [nuevo],
                    usadas + [empresa["empresa"]],
                    g
                )

    buscar(0, [], [], 0)

    if mejor_costo == float("inf"):
        mejor_costo = 0

    return {
        "costo": mejor_costo,
        "asignacion": mejor_asignacion,
        "nodos": nodos
    }