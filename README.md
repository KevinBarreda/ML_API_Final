# API de Machine Learning

Proyecto desarrollado con FastAPI para predecir:

- Contratación de estudiantes.
- Salario estimado.

## Modelos utilizados

- mejor_modelo_clasificacion.pkl
- mejor_modelo_regresion.pkl
- scaler.pkl
- scaler_regresion.pkl
- transformer.pkl

## Tecnologías

- FastAPI
- SQLAlchemy
- SQLite
- Scikit-Learn
- Joblib

## Instalación

Crear entorno virtual

```bash
python -m venv venv
```

Activar

Windows

```bash
venv\Scripts\activate
```

Instalar dependencias

```bash
pip install -r requirements.txt
```

Ejecutar

```bash
uvicorn app.main:app --reload
```

Documentación

```
http://127.0.0.1:8000/docs
```