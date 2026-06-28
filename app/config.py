import os

# Carpeta raíz del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Carpeta donde estarán los modelos
MODELOS_DIR = os.path.join(BASE_DIR, "modelos")

# Base de datos
DATABASE_URL = "sqlite:///predicciones.db"

# Modelo clasificación
MODELO_CLASIFICACION = os.path.join(
    MODELOS_DIR,
    "mejor_modelo_clasificacion.pkl"
)

# Modelo regresión
MODELO_REGRESION = os.path.join(
    MODELOS_DIR,
    "mejor_modelo_regresion.pkl"
)

# Transformer
TRANSFORMER = os.path.join(
    MODELOS_DIR,
    "transformer.pkl"
)

# Scaler clasificación
SCALER_CLASIFICACION = os.path.join(
    MODELOS_DIR,
    "scaler.pkl"
)

# Scaler regresión
SCALER_REGRESION = os.path.join(
    MODELOS_DIR,
    "scaler_regresion.pkl"
)