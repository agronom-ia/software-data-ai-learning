lotes = {}

def analizar_produccion(lotes):
    metricas = {}
    for lote, produccion in lotes.items():
        if produccion:
            produccion_total = sum(produccion)
            produccion_promedio = produccion_total / len(produccion)
            metricas[lote] = {
                "total": produccion_total,
                "promedio": produccion_promedio,
                "maxima": max(produccion),
                "minima": min(produccion)
            }
        else:
            metricas[lote] = {
                "total": None,
                "promedio": None,
                "maxima": None,
                "minima": None
            }
    if len(lotes) == 0:
        return {}, None
    else:
        max_lote = max(metricas, key=lambda x: metricas[x]['total'] if metricas[x]['total'] is not None else float('-inf'))
        if metricas[max_lote]['total'] is None:
            max_lote = None
        return metricas, max_lote

def mostrar(metricas, max_lote):
    if len(metricas) == 0:
        print("No hay lotes registrados.")
        return
    else:
        print("Metricas de producción por lote:")
        for lote, datos in metricas.items():
            print(f"Metricas del {lote}:")
            print(f"  Total: {datos['total']}")
            print(f"  Promedio: {datos['promedio']}")
            print(f"  Maxima: {datos['maxima']}")
            print(f"  Minima: {datos['minima']}")

        if max_lote is not None:
            print(f"\nEl lote con mayor producción es: {max_lote} con un total de {metricas[max_lote]['total']} Kg.")
        else:
            print("\nNo hay lotes con producción registrada.")

metricas, max_lote = analizar_produccion(lotes)
mostrar(metricas, max_lote)