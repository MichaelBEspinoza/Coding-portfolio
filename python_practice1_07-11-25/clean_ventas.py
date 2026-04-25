# =============================================================
# 🧹 DATA CLEANING (Limpieza y preparación de datos)
# =============================================================

# Importamos la librería pandas, que nos permite trabajar con tablas (DataFrames)
import pandas as pd

# Leemos el archivo CSV "ventas.csv" y lo guardamos en el DataFrame df
df = pd.read_csv("ventas.csv")

# Agregamos saltos de línea visuales para que la consola se vea más limpia
print("")
print("")

# =============================================================
# 1️⃣ Convertir la columna 'fecha' a tipo datetime (formato fecha real)
# =============================================================

# pd.to_datetime() convierte una columna de texto (string) en formato de fecha.
# Esto permite luego hacer cálculos y ordenamientos por tiempo (días, meses, etc.)
df['fecha'] = pd.to_datetime(df['fecha'])

# Mostramos los tipos de datos del DataFrame (dtypes)
# Así verificamos que 'fecha' ahora aparece como datetime64[ns]
print(df.dtypes)

print("")
print("")

# =============================================================
# 2️⃣ Limpieza de texto: quitar espacios y estandarizar formato
# =============================================================

# Recorremos las columnas de texto para limpiarlas todas en un mismo bucle
for col in ['producto', 'categoria', 'tienda']:
    # Convertimos el contenido a texto por si hay algún número mezclado
    # str.strip() elimina espacios en blanco al inicio y al final
    # str.title() pone en mayúscula la primera letra de cada palabra (ejemplo: "sucursal norte" -> "Sucursal Norte")
    df[col] = df[col].astype(str).str.strip().str.title()

print("")
print("")

# =============================================================
# 3️⃣ Calcular la venta total por fila (precio * cantidad)
# =============================================================

# Creamos una nueva columna llamada 'venta_total'
# En ella multiplicamos los valores de 'precio' por los de 'cantidad' fila por fila
df['venta_total'] = df['precio'] * df['cantidad']

# Mostramos las primeras filas con las columnas más relevantes para verificar el cálculo
print(df[['producto','precio','cantidad','venta_total']].head())

print("")
print("")

# =============================================================
# 4️⃣ Duplicados exactos y posibles duplicados lógicos
# =============================================================

# df.duplicated() devuelve True para las filas que están completamente repetidas
dup_mask = df.duplicated()

# .sum() cuenta cuántas filas True hay (cuántos duplicados exactos)
num_dups = dup_mask.sum()
print(f"Duplicados exactos encontrados: {num_dups}")

# Si quisiéramos eliminarlos, podríamos usar:
# df = df.drop_duplicates()

# También podemos buscar duplicados “lógicos”, por ejemplo:
# mismas fecha, producto y tienda (aunque cambie la cantidad o el precio)
dups_por_clave = df.duplicated(subset=['fecha','producto','tienda'], keep=False)

# Mostramos los posibles duplicados detectados
print("Posibles duplicados por (fecha, producto, tienda):")
print(df[dups_por_clave].sort_values(['fecha','producto','tienda']))

print("")
print("")

# =============================================================
# 5️⃣ Controles rápidos (revisión general del dataset)
# =============================================================

print("Valores únicos por columna:")

# .nunique() cuenta cuántos valores distintos hay en cada columna
for col in df.columns:
    print(col, "→", df[col].nunique())

# .value_counts() muestra los elementos más frecuentes en una columna (aquí los productos)
print("\nProductos más frecuentes:")
print(df['producto'].value_counts())

# Mostramos el rango de fechas (mínima y máxima) usando min() y max()
print("\nRango de fechas:", df['fecha'].min().date(), "→", df['fecha'].max().date())

# .describe() genera estadísticas básicas: promedio, mínimo, máximo, etc.
print("\nResumen venta_total:")
print(df['venta_total'].describe())

print("")
print("")

# =============================================================
# 6️⃣ Agrupaciones para análisis por categoría, tienda y producto
# =============================================================

# 🔸 Agrupamos por 'categoria' y calculamos dos cosas:
# - Total de unidades vendidas (sum de cantidad)
# - Total de ingresos (sum de venta_total)
# Luego ordenamos el resultado descendente por ingresos
ventas_por_categoria = (df.groupby('categoria', as_index=False)
                          .agg(unidades=('cantidad','sum'),
                               ingresos=('venta_total','sum'))
                          .sort_values('ingresos', ascending=False))

# Mostramos el resultado
print("\nVentas por categoría:")
print(ventas_por_categoria)

# 🔸 Agrupamos por 'tienda' (sucursales)
ventas_por_tienda = (df.groupby('tienda', as_index=False)
                        .agg(unidades=('cantidad','sum'),
                             ingresos=('venta_total','sum'))
                        .sort_values('ingresos', ascending=False))
print("\nVentas por tienda:")
print(ventas_por_tienda)

# 🔸 Agrupamos por 'producto'
ventas_por_producto = (df.groupby('producto', as_index=False)
                         .agg(unidades=('cantidad','sum'),
                              ingresos=('venta_total','sum'))
                         .sort_values('ingresos', ascending=False))
print("\nTop productos por ingresos:")
print(ventas_por_producto)

print("")
print("")

# =============================================================
# 7️⃣ Ventas por día (serie temporal)
# =============================================================

# Agrupamos por fecha y sumamos ingresos y unidades
ventas_diarias = (df.groupby('fecha', as_index=False)
                    .agg(ingresos=('venta_total','sum'),
                         unidades=('cantidad','sum'))
                    .sort_values('fecha'))

# Mostramos el resultado en tabla
print("\nVentas diarias:")
print(ventas_diarias)

# =============================================================
# 📈 Gráfico de ingresos diarios (usando matplotlib)
# =============================================================

# Importamos la librería de gráficos matplotlib
import matplotlib.pyplot as plt

# plt.figure() crea una nueva figura de gráfico
plt.figure()

# plt.plot() dibuja una línea con los valores del eje X (fecha) y Y (ingresos)
# marker='o' dibuja un punto en cada dato
plt.plot(ventas_diarias['fecha'], ventas_diarias['ingresos'], marker='o')

# Título del gráfico
plt.title('Ingresos diarios')

# Etiquetas de los ejes
plt.xlabel('Fecha')
plt.ylabel('Ingresos')

# Rotamos las etiquetas del eje X para que no se encimen
plt.xticks(rotation=45)

# Ajustamos el espacio del gráfico para que no se corte nada
plt.tight_layout()

# Mostramos el gráfico en pantalla
plt.show()

print("")
print("")

# =============================================================
# 8️⃣ Guardar las tablas limpias y resúmenes en nuevos archivos CSV
# =============================================================

# Guardamos el dataset limpio principal
df.to_csv("ventas_limpio.csv", index=False)

# Guardamos los resúmenes por categoría, tienda y producto
ventas_por_categoria.to_csv("ventas_por_categoria.csv", index=False)
ventas_por_tienda.to_csv("ventas_por_tienda.csv", index=False)
ventas_por_producto.to_csv("ventas_por_producto.csv", index=False)

# Confirmamos en la consola que se guardaron los archivos
print("\nArchivos guardados: ventas_limpio.csv y resúmenes por categoría/tienda/producto.")

print("")
print("")

