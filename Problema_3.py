"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 3: Auditoría de inventario y reabastecimiento

El programa identifica los artículos cuyo stock actual es inferior
al stock mínimo requerido y calcula la cantidad exacta que se debe pedir.
"""

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad necesaria para alcanzar el stock mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_informe(inventario):
    """Muestra el resultado de la auditoría para cada artículo."""
    print("\n" + "=" * 68)
    print("             INFORME DE AUDITORÍA DE INVENTARIO")
    print("=" * 68)
    print(f'{"Código":<10}{"Artículo":<22}{"Stock actual":>14}{"Cantidad a pedir":>18}')
    print("-" * 68)

    articulos_reabastecer = 0

    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"{codigo:<10}{nombre:<22}{stock_actual:>14}{cantidad_pedir:>18}")

        if cantidad_pedir > 0:
            articulos_reabastecer += 1

    print("-" * 68)
    print(f"Artículos que necesitan reabastecimiento: {articulos_reabastecer}")
    print("=" * 68)


def main():
    # Matriz de datos: [Código, Nombre, Stock actual, Stock mínimo requerido]
    inventario = [
        ["A001", "Teclado", 8, 15],
        ["A002", "Mouse", 25, 20],
        ["A003", "Monitor", 3, 8],
        ["A004", "Cable HDMI", 12, 12],
        ["A005", "Memoria USB", 4, 10]
    ]

    generar_informe(inventario)


if __name__ == "__main__":
    main()
