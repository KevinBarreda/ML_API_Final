from sqlalchemy.orm import Session

from app import models


# ==========================================
# CREAR PREDICCIÓN
# ==========================================

def crear_prediccion(
    db: Session,
    datos,
    clasificacion: str,
    salario: float
):

    registro = models.Prediccion(

        age=datos.age,

        gender=datos.gender,

        cgpa=datos.cgpa,

        branch=datos.branch,

        college_tier=datos.college_tier,

        attendance_percentage=datos.attendance_percentage,

        backlogs=datos.backlogs,

        study_hours_per_day=datos.study_hours_per_day,

        coding_skill_score=datos.coding_skill_score,

        aptitude_score=datos.aptitude_score,

        logical_reasoning_score=datos.logical_reasoning_score,

        certifications_count=datos.certifications_count,

        projects_count=datos.projects_count,

        github_repos=datos.github_repos,

        internships_count=datos.internships_count,

        communication_skill_score=datos.communication_skill_score,

        mock_interview_score=datos.mock_interview_score,

        extracurricular_score=datos.extracurricular_score,

        leadership_score=datos.leadership_score,

        volunteer_experience=datos.volunteer_experience,

        resultado_clasificacion=clasificacion,

        salario_estimado=salario

    )

    db.add(registro)

    db.commit()

    db.refresh(registro)

    return registro


# ==========================================
# LISTAR TODAS LAS PREDICCIONES
# ==========================================

def obtener_predicciones(db: Session):

    return db.query(
        models.Prediccion
    ).all()


# ==========================================
# BUSCAR POR ID
# ==========================================

def obtener_prediccion(
    db: Session,
    id: int
):

    return db.query(
        models.Prediccion
    ).filter(
        models.Prediccion.id == id
    ).first()


# ==========================================
# ELIMINAR
# ==========================================

def eliminar_prediccion(
    db: Session,
    id: int
):

    registro = obtener_prediccion(
        db,
        id
    )

    if registro:

        db.delete(registro)

        db.commit()

    return registro


# ==========================================
# ACTUALIZAR
# ==========================================

def actualizar_prediccion(
    db: Session,
    id: int,
    datos
):

    registro = obtener_prediccion(
        db,
        id
    )

    if registro is None:

        return None

    registro.age = datos.age

    registro.gender = datos.gender

    registro.cgpa = datos.cgpa

    registro.branch = datos.branch

    registro.college_tier = datos.college_tier

    registro.attendance_percentage = datos.attendance_percentage

    registro.backlogs = datos.backlogs

    registro.study_hours_per_day = datos.study_hours_per_day

    registro.coding_skill_score = datos.coding_skill_score

    registro.aptitude_score = datos.aptitude_score

    registro.logical_reasoning_score = datos.logical_reasoning_score

    registro.certifications_count = datos.certifications_count

    registro.projects_count = datos.projects_count

    registro.github_repos = datos.github_repos

    registro.internships_count = datos.internships_count

    registro.communication_skill_score = datos.communication_skill_score

    registro.mock_interview_score = datos.mock_interview_score

    registro.extracurricular_score = datos.extracurricular_score

    registro.leadership_score = datos.leadership_score

    registro.volunteer_experience = datos.volunteer_experience

    db.commit()

    db.refresh(registro)

    return registro