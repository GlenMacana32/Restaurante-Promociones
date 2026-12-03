# DATOS PERSONALES Y DEL PROYECTO
# Nombre: Glen Aimar Macana Garcia
# Grupo:  (213022_774)
# Programa: Ingeniería de Sistemas (ECBTI)
# Código Fuente: Autoría propia
# Asignatura: Fundamentos de Programación
# =========================================================================

from typing import List, Tuple, Any

# ------------------------------------------------------------------------------
# R2: CONSTANTES Y PARÁMETROS GLOBALES DE NEGOCIO
# ------------------------------------------------------------------------------
CATEGORIA_OBJETIVO: str = "Plato Fuerte"
UMBRAL_PRECIO: float = 25000.0
PORCENTAJE_DESCUENTO: float = 0.15  # 15% de descuento


def calcular_precio_final(
    precio_base: float,
    categoria: str,
    categoria_objetivo: str = CATEGORIA_OBJETIVO,
    umbral_precio: float = UMBRAL_PRECIO
) -> Tuple[float, float, bool]:
    """
    R3: Módulo encargado de calcular el precio final de un producto evaluando
    la lógica de negocio para promociones.

    Parámetros:
        precio_base (float): Precio original del producto.
        categoria (str): Categoría a la que pertenece el producto.
        categoria_objetivo (str): Categoría elegible para la promoción.
        umbral_precio (float): Valor mínimo de precio base para aplicar descuento.

    Retorna:
        Tuple[float, float, bool]:
            - precio_final (float): Precio tras aplicar la promoción (si corresponde).
            - monto_descuento (float): Valor en dinero descontado.
            - aplica_promocion (bool): Verdadero si se aplicó el descuento.
    """
    # Verificación de condiciones de la regla de negocio (Operador AND)
    es_categoria_objetivo: bool = (categoria.strip().lower() == categoria_objetivo.strip().lower())
    supera_umbral: bool = (precio_base > umbral_precio)

    if es_categoria_objetivo and supera_umbral:
        monto_descuento: float = precio_base * PORCENTAJE_DESCUENTO
        precio_final: float = precio_base - monto_descuento
        aplica_promocion: bool = True
    else:
        monto_descuento = 0.0
        precio_final = precio_base
        aplica_promocion = False

    return precio_final, monto_descuento, aplica_promocion


def inicializar_menu() -> List[List[Any]]:
    """
    R1: Módulo de definición e inicialización de la matriz del menú.

    Retorna:
        List[List[Any]]: Matriz bidimensional con el menú de productos.
                        Estructura: [Nombre, Categoría, Precio base]
    """
    matriz_menu: List[List[Any]] = [
        ["Bandeja Paisa",    "Plato Fuerte", 32000.0],
        ["Sancocho Criollo", "Plato Fuerte", 22000.0],
        ["Ceviche Mixto",    "Entrada",      28000.0],
        ["Empanada Gourmet", "Entrada",       8000.0],
        ["Lomo al Trapo",    "Plato Fuerte", 45000.0],
        ["Flan de Coco",     "Postre",       12000.0],
        ["Jugo Natural",     "Bebida",        7000.0]
    ]
    return matriz_menu


def procesar_y_mostrar_menu(matriz_menu: List[List[Any]]) -> None:
    """
    R4 & R5: Módulo encargado de recorrer la matriz, invocar la función de cálculo
    y mostrar por consola el reporte formateado de los productos.

    Parámetros:
        matriz_menu (List[List[Any]]): Matriz con los datos del menú del restaurante.
    """
    print("=" * 85)
    print("            RESTAURANTE EL SAZÓN - GESTIÓN DE MENÚ Y PROMOCIONES")
    print("=" * 85)
    print(f" Promoción Activa : 15% Descuento en '{CATEGORIA_OBJETIVO}' con precio > ${UMBRAL_PRECIO:,.2f}")
    print("-" * 85)

    # Encabezado de la tabla de salida
    encabezado = f"{'PRODUCTO':<20} | {'CATEGORÍA':<14} | {'P. BASE ($)':<12} | {'ESTADO PROMO':<14} | {'P. FINAL ($)':<12}"
    print(encabezado)
    print("-" * 85)

    # R4: Recorrido iterativo de la matriz bidimensional
    for fila in matriz_menu:
        nombre_prod: str = fila[0]               # columna 0: Nombre
        cat_prod: str = fila[1]                  # columna 1: Categoría
        precio_base: float = float(fila[2])      # columna 2: Precio base

        # R3: Invocación modular
        precio_final, descuento, aplica_promo = calcular_precio_final(precio_base, cat_prod)

        # Formateo estético de salida
        estado_promo: str = "Aplica 15%" if aplica_promo else "Sin Promo"

        # R5: Salida formateada por pantalla
        print(f"{nombre_prod:<20} | {cat_prod:<14} | ${precio_base:>11,.2f} | {estado_promo:<14} | ${precio_final:>11,.2f}")

    print("=" * 85)


def main() -> None:
    """
    Función principal de control de ejecución del sistema.
    """
    # Carga de la matriz
    menu_restaurante: List[List[Any]] = inicializar_menu()

    # Procesamiento y visualización
    procesar_y_mostrar_menu(menu_restaurante)


if __name__ == "__main__":
    main()
