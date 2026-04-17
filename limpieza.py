import pandas as pd

# Define la ruta de tu archivo (ajusta el nombre exacto)
ruta = r"Analisis_Importaciones_2025_Limpio.csv"

try:
    # Intentamos cargar detectando el separador automáticamente
    data = pd.read_csv(ruta, sep=None, engine='python', on_bad_lines='warn')
    print("✅ Archivo cargado exitosamente.")
except Exception as e:
    print(f"❌ Error al cargar el archivo: {e}")
    
# Ver las primeras 5 filas
print("\n--- Primeras filas ---")
print(data.head())

# Ver tipos de datos y valores nulos
print("\n--- Información general ---")
data.info()

# Ver dimensiones
print(f"\nTotal de filas: {data.shape[0]} | Total de columnas: {data.shape[1]}")

# 1. Quitar duplicados
antes = data.shape[0]
data = data.drop_duplicates()
despues = data.shape[0]
print(f"\nSe eliminaron {antes - despues} filas duplicadas.")

# 2. Manejo de nulos (ejemplo: borrar filas donde falten datos clave)
# data = data.dropna(subset=['columna_importante']) 

# 3. Limpiar espacios en blanco en los nombres de columnas
data.columns = data.columns.str.strip()
# - - -- -  -  - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -  - - - -  - - - - 
print("\n--- Conteo de valores nulos por columna ---")
print(data.isnull().sum())

print("\n--- Tipos de datos actuales ---")
print(data.dtypes)

# Limpia espacios extra en todas las columnas que sean texto
df_obj = data.select_dtypes(['object'])
data[df_obj.columns] = df_obj.apply(lambda x: x.str.strip())
print("\n✅ Espacios en blanco eliminados en columnas de texto.")


print("\n--- Resumen estadístico de valores numéricos ---")
print(data.describe())

# 1. Limpiar FOBDOL (viene como string con puntos y comas: "99.741,89")
df[' FOBDOL '] = df[' FOBDOL '].str.replace('.', '', regex=False).str.replace(',', '.', regex=False).astype(float)

# 2. Agrupar por país y sumar el FOB total
top_paises = df.groupby('COD_PAI4')[' FOBDOL '].sum().sort_values(ascending=False).head(5)

# 3. Calcular participación porcentual
top_paises_pct = (top_paises / df[' FOBDOL '].sum()) * 100