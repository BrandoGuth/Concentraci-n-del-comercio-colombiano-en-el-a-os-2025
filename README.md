# 📦 Análisis de Comercio Exterior Colombia 2025
 
Proyecto de análisis de datos de comercio exterior (importaciones y exportaciones) de Colombia para el año 2025, usando Python para la limpieza y transformación de datos, y Power BI para la visualización e inteligencia de negocios.
 
---
 
## 🗂️ Estructura del Proyecto
 
```
COMERCIO/
├── AnalisisComercial.pdf                  # Informe ejecutivo con los hallazgos del análisis
├── Concentracion_De_Comercio.pbix         # Dashboard interactivo en Power BI
└── analisis_anual/
    ├── main.py                            # Script de exploración y limpieza de importaciones
    ├── limpieza.py                        # Script de limpieza avanzada y análisis de exportaciones
    ├── requirements.txt                   # Dependencias Python
    ├── Analisis_Importaciones_2025_Limpio.csv  # Dataset de importaciones procesado
    └── Expo_2025/                         # Datos de exportaciones por mes
        ├── Enero.csv
        ├── Febrero.csv
        ├── Marzo.csv
        ├── Abril.csv
        ├── Mayo.csv
        ├── Junio.csv
        ├── Julio.csv
        ├── Agosto.csv
        ├── Septiembre.csv
        ├── Octubre.csv
        └── Noviembre.csv
```
 
---
 
## 🎯 Objetivo
 
Analizar el comportamiento del comercio exterior colombiano durante 2025, identificando:
 
- **Principales países de origen** en importaciones y destino en exportaciones
- **Partidas arancelarias** más relevantes por volumen y valor FOB
- **Concentración del comercio** por departamento, aduana y vía de transporte
- **Tendencias mensuales** en valor FOB (USD) y peso neto (KG)
---
 
## 🛠️ Tecnologías Utilizadas
 
| Herramienta | Uso |
|---|---|
| **Python 3.x** | Limpieza, transformación y exploración de datos |
| **Pandas** | Manipulación de DataFrames y procesamiento de CSV |
| **NumPy** | Operaciones numéricas |
| **Matplotlib** | Visualizaciones exploratorias |
| **Power BI** | Dashboard interactivo y reportes ejecutivos |
 
---
 
## ⚙️ Instalación y Uso
 
### 1. Clonar el repositorio
 
```bash
git clone https://github.com/tu-usuario/comercio-exterior-2025.git
cd comercio-exterior-2025/analisis_anual
```
 
### 2. Crear entorno virtual e instalar dependencias
 
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
 
pip install -r requirements.txt
```
 
### 3. Ejecutar los scripts
 
```bash
# Exploración y limpieza inicial del dataset de importaciones
python main.py
 
# Limpieza avanzada y análisis de exportaciones por país
python limpieza.py
```
 
### 4. Visualizar el Dashboard
 
Abrir el archivo `Concentracion_De_Comercio.pbix` con **Power BI Desktop**.
 
---
 
## 📊 Datos
 
Los datos provienen de registros oficiales de comercio exterior de Colombia (DIAN / DANE), en formato CSV separado por punto y coma (`;`), con campos como:
 
| Campo | Descripción |
|---|---|
| `FECH` | Periodo (formato AAAAMM) |
| `Pais_Origen_Destino` | Nombre del país |
| `COD_PAI4` | Código ISO del país |
| `Partida_Arancelaria` | Código arancelario del bien |
| `FOBDOL` | Valor FOB en dólares USD |
| `FOBPES` | Valor FOB en pesos colombianos |
| `PNK` | Peso neto en kilogramos |
| `VIA` | Vía de transporte (aéreo, marítimo, etc.) |
| `DPTO1` / `DPTO2` | Departamento de origen/destino |
 
> **Nota:** Los archivos CSV de datos crudos **no están incluidos** en el repositorio por su tamaño (algunos superan los 60 MB). El dataset limpio `Analisis_Importaciones_2025_Limpio.csv` tampoco se incluye por la misma razón. Se recomienda obtenerlos de la fuente oficial o solicitarlos al autor.
 
---
 
## 📁 Descripción de los Scripts
 
### `main.py`
Script de exploración inicial del dataset de importaciones:
- Carga el CSV con detección automática de separador
- Inspecciona dimensiones, tipos de datos y valores nulos
- Elimina duplicados
- Normaliza columnas de texto (strip de espacios)
- Genera resumen estadístico descriptivo
### `limpieza.py`
Script de limpieza avanzada enfocado en exportaciones:
- Convierte el campo `FOBDOL` de formato europeo (`99.741,89`) a float
- Agrupa por país de destino y calcula el FOB total
- Calcula la participación porcentual por país (concentración de comercio)
---
 
## 📄 Informe
 
El archivo `AnalisisComercial.pdf` contiene el informe ejecutivo con los principales hallazgos, gráficos y conclusiones del análisis.
 
---
 
## 👤 Autor
 
Desarrollado como proyecto de análisis de datos aplicado al comercio exterior colombiano.
 
---
 
## 📜 Licencia
 
Este proyecto es de uso educativo y demostrativo. Los datos utilizados son de carácter público.
 
