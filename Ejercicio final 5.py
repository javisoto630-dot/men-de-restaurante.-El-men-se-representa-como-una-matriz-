# ==========================================
# Programa: Promoción Menú Restaurante
# Autor: Javier Andrés Soto
# ==========================================

# Matriz del menú:
# [Nombre, Categoría, Precio Base]

menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 32000],
    ["Ensalada", "Saludable", 18000],
    ["Pasta", "Italiana", 28000],
    ["Jugo Natural", "Bebida", 12000],
    ["Sushi", "Japonesa", 45000]
]

# Categoría objetivo para aplicar descuento
categoria_objetivo = "Comida Rapida"

# Umbral mínimo para aplicar descuento
umbral_precio = 20000


# ==========================================
# Función para calcular precio final
# ==========================================
def calcular_precio_final(categoria, precio):
    
    # Verificar condiciones
    if categoria == categoria_objetivo and precio > umbral_precio:
        
        descuento = precio * 0.15
        precio_final = precio - descuento
        
    else:
        precio_final = precio

    return precio_final


# ==========================================
# Mostrar resultados
# ==========================================
print("========= MENÚ DEL RESTAURANTE =========")

for producto in menu:
    
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    # Llamar función
    precio_final = calcular_precio_final(categoria, precio_base)

    # Mostrar resultados
    print("\nProducto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", precio_final)