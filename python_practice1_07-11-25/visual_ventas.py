# =============================================================
# 🎨 VISUALIZACIONES DE DATOS - BLOQUE VISUAL
# =============================================================

import pandas as pd
import matplotlib.pyplot as plt

# Leemos los archivos limpios que guardamos antes
df = pd.read_csv("ventas_limpio.csv")
ventas_por_categoria = pd.read_csv("ventas_por_categoria.csv")
ventas_por_tienda = pd.read_csv("ventas_por_tienda.csv")
ventas_por_producto = pd.read_csv("ventas_por_producto.csv")

print()
print()

# =============================================================
# 🔹 Gráfico de barras: Ingresos por categoría
# =============================================================

plt.figure(figsize=(6,4))  # tamaño del gráfico (ancho, alto)

# Usamos plt.bar para crear las barras
plt.bar(ventas_por_categoria['categoria'], ventas_por_categoria['ingresos'], color='gold')

# Título y etiquetas
plt.title('Ingresos por Categoría')
plt.xlabel('Categoría')
plt.ylabel('Ingresos (₡)')

# Agregamos etiquetas con los valores encima de cada barra
for i, v in enumerate(ventas_por_categoria['ingresos']):
    plt.text(i, v + 50, str(v), ha='center', fontweight='bold')

plt.tight_layout()
plt.show()

print()
print()

# =============================================================
# 🔸 Gráfico de pastel: Proporción de ingresos por categoría
# =============================================================

plt.figure(figsize=(6,6))

plt.pie(ventas_por_categoria['ingresos'],
        labels=ventas_por_categoria['categoria'],
        autopct='%1.1f%%',
        startangle=90,
        colors=['#FFD700','#FF9999','#87CEEB'])

plt.title('Proporción de ingresos por categoría')
plt.show()


print()
print()

# =============================================================
# 🔹 Gráfico de barras horizontales: Ingresos por tienda
# =============================================================

plt.figure(figsize=(7,4))

plt.barh(ventas_por_tienda['tienda'], ventas_por_tienda['ingresos'], color='skyblue')

plt.title('Ingresos por Tienda')
plt.xlabel('Ingresos (₡)')
plt.ylabel('Tienda')

# Agregar etiquetas con valores al final de cada barra
for i, v in enumerate(ventas_por_tienda['ingresos']):
    plt.text(v + 50, i, str(v), va='center')

plt.tight_layout()
plt.show()


print()
print()

# =============================================================
# 🔸 Gráfico combinado: Unidades vs Ingresos por producto
# =============================================================

fig, ax1 = plt.subplots(figsize=(8,5))

# Barras para ingresos
ax1.bar(ventas_por_producto['producto'], ventas_por_producto['ingresos'], color='gold', alpha=0.7)
ax1.set_xlabel('Producto')
ax1.set_ylabel('Ingresos (₡)', color='gold')

# Línea para unidades (usa un segundo eje Y)
ax2 = ax1.twinx()
ax2.plot(ventas_por_producto['producto'], ventas_por_producto['unidades'], color='blue', marker='o')
ax2.set_ylabel('Unidades Vendidas', color='blue')

plt.title('Unidades vs Ingresos por Producto')
plt.tight_layout()
plt.show()


print()
print()

# =============================================================
# 🔹 Gráfico de línea: Ingresos diarios con estilo
# =============================================================

ventas_diarias = df.groupby('fecha', as_index=False).agg(ingresos=('venta_total','sum'))

plt.figure(figsize=(7,4))
plt.plot(ventas_diarias['fecha'], ventas_diarias['ingresos'], color='green', marker='o', linestyle='-', linewidth=2)

plt.title('Evolución de Ingresos Diarios')
plt.xlabel('Fecha')
plt.ylabel('Ingresos (₡)')
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()


print()
print()

print(plt.style.available)
#para ver todos los estilos disponibles