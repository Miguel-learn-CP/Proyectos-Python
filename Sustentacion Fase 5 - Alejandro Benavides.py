"""
Fase 5 - Evaluación Final POA
Fundamentos de Programación (213022) - UNAD
Problema 3: Control de inventario y reabastecimiento
Estudiante: Alejandro Miguel Benavides Pantoja
"""
# Programa para calcular el reabastecimiento de un inventario.

# Mensaje de bienvenida
print("BIENVENIDO AL SISTEMA DE INFORMES DE REABASTECIMIENTO".center(60, "-"))
print("-" * 60)
print()


# R1: Definir la matriz de inventario (al menos 5 artículos)
# Formato por fila: [Código, Nombre, Stock actual, Stock mínimo requerido]

inventario = [
    [301, "Atun Importadora", 20, 30],
    [302, "Fosforos", 50, 40],
    [303, "Harina", 5, 15],
    [304, "Jabon Protex", 12, 12],
    [305, "Absolut", 3, 10],
]


# R2: Módulo (función) que recibe los stocks y retorna la cantidad a pedir
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    # R3: regla de negocio (comparar los stocks y calcular la cantidad)
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


# R4, R5 y R6: Recorrer la matriz, mostrar el informe de cada artículo
# y contar los artículos que requieren reabastecimiento
def mostrar_informe(inventario):
    print("INFORME DE REABASTECIMIENTO")
    print("-" * 40)
    print()
    articulos_a_pedir = 0 #Contador de Articulos que necesitan reabastecimiento
    # R4: recorrer la matriz fila por fila
    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        Abastecimiento = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        # R5: informe por artículo
        print(f"{nombre}:")
        print(f"   Tienes {stock_actual} unidades y el stock mínimo es de {stock_minimo}.")
        # R6: contar los artículos a reabastecer
        if Abastecimiento > 0:
            articulos_a_pedir += 1
            print(f"   Necesitas reabastecer {Abastecimiento} unidades.")
        else:
            print("   No necesitas reabastecer.")
        print()
    return articulos_a_pedir



# R7: Mostrar el total de artículos a reabastecer
total = mostrar_informe(inventario)
print("-" * 40)
print(f"Artículos que requieren reabastecimiento: {total}")