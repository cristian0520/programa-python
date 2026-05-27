# ============================================================
# Fundamentos de Programación - Código: 213022
# Fase 5 - Evaluación Final POA
# Problema 2: Gestión de Precios del Menú de Restaurante
# Estudiante: Cristian Andrés Rodríguez Herrera
# ============================================================

# ── MÓDULO: calcular precio final con promoción ──────────────
def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15% de descuento
    si el producto pertenece a la categoría objetivo Y su precio base
    supera el umbral definido. De lo contrario mantiene el precio base.

    Parámetros:
        precio_base       (float): precio original del producto
        categoria         (str)  : categoría del producto
        categoria_objetivo(str)  : categoría que aplica descuento
        umbral_precio     (float): precio mínimo para aplicar descuento

    Retorna:
        float: precio final del producto
    """
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - 0.15)
    else:
        precio_final = precio_base
    return precio_final


# ── MÓDULO: mostrar encabezado del informe ───────────────────
def mostrar_encabezado():
    print("=" * 65)
    print("       RESTAURANTE EL BUEN SABOR - INFORME DE PRECIOS")
    print("=" * 65)
    print(f"{'PRODUCTO':<22} {'CATEGORÍA':<14} {'PRECIO BASE':>11} {'PRECIO FINAL':>12} {'ESTADO':>8}")
    print("-" * 65)


# ── MÓDULO: mostrar fila del producto ────────────────────────
def mostrar_fila(producto, categoria, precio_base, precio_final):
    if precio_final < precio_base:
        estado = "15% OFF"
    else:
        estado = "-"
    print(f"{producto:<22} {categoria:<14} ${precio_base:>9.2f} ${precio_final:>10.2f} {estado:>8}")


# ── MÓDULO: mostrar resumen de la promoción ──────────────────
def mostrar_resumen(menu, categoria_objetivo, umbral_precio):
    total_ahorro = 0
    productos_con_descuento = 0
    for fila in menu:
        _, categoria, precio_base = fila
        precio_final = calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio)
        ahorro = precio_base - precio_final
        total_ahorro += ahorro
        if ahorro > 0:
            productos_con_descuento += 1

    print("-" * 65)
    print(f"\n  Categoría con promoción : {categoria_objetivo}")
    print(f"  Umbral mínimo de precio : ${umbral_precio:.2f}")
    print(f"  Productos con descuento : {productos_con_descuento}")
    print(f"  Ahorro total generado   : ${total_ahorro:.2f}")
    print("=" * 65)


# ── PROGRAMA PRINCIPAL ───────────────────────────────────────
def main():
    # Matriz del menú: [Nombre del Producto, Categoría, Precio Base]
    menu = [
        ["Bandeja Paisa",      "Plato Fuerte",  32500],
        ["Ajiaco Santafereño", "Plato Fuerte",  28000],
        ["Empanadas (3 und)",  "Entrada",        9500],
        ["Ensalada César",     "Entrada",       14000],
        ["Jugo de Maracuyá",   "Bebida",         7000],
        ["Limonada de Coco",   "Bebida",         8500],
        ["Trucha a la Plancha","Plato Fuerte",  38000],
        ["Patacones con Hogao","Entrada",       11500],
    ]

    # Parámetros de la promoción
    CATEGORIA_OBJETIVO = "Plato Fuerte"
    UMBRAL_PRECIO      = 25000          # descuento aplica si precio > $25.000

    mostrar_encabezado()

    for fila in menu:
        nombre, categoria, precio_base = fila
        precio_final = calcular_precio_final(
            precio_base, categoria, CATEGORIA_OBJETIVO, UMBRAL_PRECIO
        )
        mostrar_fila(nombre, categoria, precio_base, precio_final)

    mostrar_resumen(menu, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)


# ── PUNTO DE ENTRADA ─────────────────────────────────────────
if __name__ == "__main__":
    main()
