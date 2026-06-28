import joblib
import pandas as pd

from app.config import (
    MODELO_CLASIFICACION,
    MODELO_REGRESION,
    SCALER_CLASIFICACION,
    SCALER_REGRESION,
    TRANSFORMER
)

# ================================
# Cargar modelos una sola vez
# ================================

modelo_clasificacion = joblib.load(MODELO_CLASIFICACION)

modelo_regresion = joblib.load(MODELO_REGRESION)

transformer = joblib.load(TRANSFORMER)

scaler_clasificacion = joblib.load(SCALER_CLASIFICACION)

scaler_regresion = joblib.load(SCALER_REGRESION)


# ================================
# Convertir JSON recibido a DataFrame
# ================================

def convertir_dataframe(datos):

    df = pd.DataFrame([{

        "age": datos.age,

        "gender": datos.gender,

        "cgpa": datos.cgpa,

        "branch": datos.branch,

        "college_tier": datos.college_tier,

        "attendance_percentage": datos.attendance_percentage,

        "backlogs": datos.backlogs,

        "study_hours_per_day": datos.study_hours_per_day,

        "coding_skill_score": datos.coding_skill_score,

        "aptitude_score": datos.aptitude_score,

        "logical_reasoning_score": datos.logical_reasoning_score,

        "certifications_count": datos.certifications_count,

        "projects_count": datos.projects_count,

        "github_repos": datos.github_repos,

        "internships_count": datos.internships_count,

        "communication_skill_score": datos.communication_skill_score,

        "mock_interview_score": datos.mock_interview_score,

        "extracurricular_score": datos.extracurricular_score,

        "leadership_score": datos.leadership_score,

        "volunteer_experience": datos.volunteer_experience

    }])

    return df


# ================================
# Clasificación
# ================================

def predecir_clasificacion(datos):

    df = convertir_dataframe(datos)

    datos_transformados = transformer.transform(df)

    datos_escalados = scaler_clasificacion.transform(
        datos_transformados
    )

    prediccion = modelo_clasificacion.predict(
        datos_escalados
    )

    if prediccion[0] == 1:

        return "SERA CONTRATADO"

    return "NO SERA CONTRATADO"


# ================================
# Regresión
# ================================

def predecir_salario(datos):

    df = convertir_dataframe(datos)

    datos_transformados = transformer.transform(df)

    datos_escalados = scaler_regresion.transform(
        datos_transformados
    )

    salario = modelo_regresion.predict(
        datos_escalados
    )

    return float(round(salario[0],2))


# ================================
# Ambas predicciones
# ================================

def ejecutar_predicciones(datos):

    clasificacion = predecir_clasificacion(datos)

    salario = predecir_salario(datos)

    return {

        "resultado_clasificacion": clasificacion,

        "salario_estimado": salario

    }