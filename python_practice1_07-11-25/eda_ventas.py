# EDA (ANALISIS EXPLORATORIO)
import pandas as pd

# 1️⃣ Cargar el dataset
df = pd.read_csv("ventas.csv")

# 2️⃣ Ver las primeras filas
print("📋 Primeras filas del dataset:")
print(df.head(), "\n")

# 3️⃣ Información general
print("ℹ️ Información del dataset:")
print(df.info(), "\n")

# 4️⃣ Estadísticas descriptivas
print("📊 Estadísticas numéricas:")
print(df.describe(), "\n")
