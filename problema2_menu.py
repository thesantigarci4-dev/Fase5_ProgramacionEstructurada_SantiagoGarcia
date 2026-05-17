# Problema 2 - Menú restaurante
# Autor: Santiago García
# Fecha: Mayo 2026

menu = [
    ["Pizza", "Comida", 25000],
    ["Hamburguesa", "Comida", 18000],
    ["Jugo", "Bebida", 8000],
    ["Café", "Bebida", 6000],
    ["Helado", "Postre", 12000],
    ["Pastel", "Postre", 22000]
]

def calcular_precio_final(producto, categoria_objetivo, umbral):
    nombre, categoria, precio = producto
    if categoria == categoria_objetivo and precio > umbral:
        precio_final = precio * 0.85  # aplica 15% descuento
    else:
        precio_final = precio
    return precio_final

categoria_objetivo = "Comida"
umbral = 20000

print("=== Resultados Promoción ===")
for producto in menu:
    precio_final = calcular_precio_final(producto, categoria_objetivo, umbral)
    print(f"Producto: {producto[0]} | Base: {producto[2]} | Final: {precio_final}")