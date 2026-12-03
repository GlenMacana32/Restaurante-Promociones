# 🍽️ Sistema de Gestión de Menú y Promociones - Restaurante El Sazón

## 📌 Información del Estudiante y Curso
* **Nombre del Estudiante:** Glen Aimar Macana Garcia.
* **Grupo:** (213022_774)
* **Programa Académico:** Ingeniería de Sistemas (ECBTI)
* **Curso:** Fundamentos de Programación
* **Problema Resuelto:** Problema 2 - Promociones en Menú de Restaurante
* **Código Fuente:** Autoría Propia

---

## 📝 Descripción del Problema
El sistema gestiona la matriz del menú de un restaurante estructurada bajo el formato `[Nombre del producto, Categoría, Precio base]`. El programa implementa la lógica de negocio modular para aplicar un **15 % de descuento** a los productos que cumplan simultáneamente dos condiciones lógicas (operador `AND`):
1. Pertenecer a una **categoría objetivo** previamente definida (ej. *"Plato Fuerte"*).
2. Tener un **precio base estrictamente mayor a un umbral** establecido (ej. *$25.000,00*).

---

## 📋 Tabla de Requerimientos del Software

| Identificación del requerimiento | Descripción | Entradas | Transformación / Memoria | Resultados (Salidas) |
|---|---|---|---|---|
| R1 | Definir e inicializar la matriz de datos del menú con al menos 6 productos de diversas categorías. | Datos estructurados del menú (Nombre, Categoría, Precio base). | Almacenamiento bidimensional en memoria (`matriz_menu`). | Matriz cargada en memoria. |
| R2 | Establecer los parámetros globales de la promoción (Categoría objetivo, Umbral de precio, Porcentaje de descuento). | Constantes del sistema: `CATEGORIA_OBJETIVO`, `UMBRAL_PRECIO`, `PORCENTAJE_DESCUENTO`. | Asignación de variables de configuración global en memoria. | Parámetros de negocio inicializados. |
| R3 | Implementar la función modular que evalúa las condiciones de la promoción y calcula el precio final. | Datos de un producto: `precio_base`, `categoria`, así como los parámetros de promoción. | Evaluación condicional doble (`if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO`). Cálculo del 15 % de descuento si cumple ambas premisas. | `precio_final`, `monto_descuento`, `aplica_promocion`. |
| R4 | Iterar a través de la matriz del menú aplicando el cálculo modular a cada elemento. | Matriz bidimensional `matriz_menu`. | Recorrido mediante ciclo iterativo (`for`) enviando cada registro al módulo de cálculo. | Datos procesados para cada producto del menú. |
| R5 | Presentar los resultados en formato tabular claro y legible en consola. | Nombre del producto, Categoría, Precio base, Estado de promoción y Precio final. | Formateo estético de cadenas de texto en terminal. | Reporte impreso en pantalla con el resumen del menú procesado.|

---

## 🔀 Diagrama de flujo

El siguiente diagrama representa la carga de la matriz, el recorrido de los productos, la evaluación de las condiciones de la promoción y la presentación del precio final.

![Diagrama de flujo de la solución](diagrama_flujo_descuento_menu.png)

## 🧪 Pruebas de escritorio

Para garantizar la exactitud algorítmica, evaluamos los estados de las variables en memoria utilizando los valores de entrada reales del programa.

**Parámetros de configuración:**

* `CATEGORIA_OBJETIVO = "Plato Fuerte"`
* `UMBRAL_PRECIO = 25000.0`
* `PORCENTAJE_DESCUENTO = 0.15` (15 %)

| Iteración | Variable producto (Nombre) | Variable producto (Categoría) | Variable producto (`precio_base`) | Condición 1: `categoria == "Plato Fuerte"` | Condición 2: `precio_base > 25000.0` | Evaluación Lógica (C1 AND C2) | Variable `descuento` | Variable `precio_final` | Estado Promoción |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Bandeja Paisa | Plato Fuerte | \$ 32.000,00 | V | V | VERDADERO | \$ 4.800,00 | \$ 27.200,00 | Aplicó 15% |
| 2 | Sancocho Criollo | Plato Fuerte | \$ 22.000,00 | V | F | FALSO | \$ 0,00 | \$ 22.000,00 | No Aplica |
| 3 | Ceviche Mixto | Entrada | \$ 28.000,00 | F | V | FALSO | \$ 0,00 | \$ 28.000,00 | No Aplica |
| 4 | Empanada Gourmet | Entrada | \$ 8.000,00 | F | F | FALSO | \$ 0,00 | \$ 8.000,00 | No Aplica |
| 5 | Lomo al Trapo | Plato Fuerte | \$ 45.000,00 | V | V | VERDADERO | \$ 6.750,00 | \$ 38.250,00 | Aplicó 15% |
| 6 | Flan de Coco | Postre | \$ 12.000,00 | F | F | FALSO | \$ 0,00 | \$ 12.000,00 | No Aplica |
| 7 | Jugo Natural | Bebida | \$ 7.000,00 | F | F | FALSO | \$ 0,00 | \$ 7.000,00 | No Aplica |


## 🛠️ Estructura del Código y Ejecución

El código fuente principal está desarrollado en **Python 3** aplicando el diseño descendente (*Top-Down*) y la programación estructurada con funciones modulares.

## Evidencias de ejecución en la terminal

![Evidencia de la solución](Evidencia_resultado_terminal.png)

### Requisitos Previos:
* Tener instalado **Python 3.10** o una versión superior.
* La solución fue probada con Python 3.14.7

### Instrucciones de Ejecución:
1. Clonar el repositorio localmente o descargar el archivo ```Problema2_Restaurante.py.´´´
2. Abrir la consola de comandos o terminal en el directorio del proyecto.
3. Ejecutar el siguiente comando:
```bash
python Problema2_Restaurante.py
´´´


