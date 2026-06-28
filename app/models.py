from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy import DateTime

from datetime import datetime

from app.database import Base


class Prediccion(Base):

    __tablename__ = "predicciones"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    age = Column(Integer)

    gender = Column(String)

    cgpa = Column(Float)

    branch = Column(String)

    college_tier = Column(String)

    attendance_percentage = Column(Float)

    backlogs = Column(Integer)

    study_hours_per_day = Column(Float)

    coding_skill_score = Column(Float)

    aptitude_score = Column(Float)

    logical_reasoning_score = Column(Float)

    certifications_count = Column(Integer)

    projects_count = Column(Integer)

    github_repos = Column(Integer)

    internships_count = Column(Integer)

    communication_skill_score = Column(Float)

    mock_interview_score = Column(Float)

    extracurricular_score = Column(Float)

    leadership_score = Column(Float)

    volunteer_experience = Column(String)

    resultado_clasificacion = Column(String)

    salario_estimado = Column(Float)

    fecha = Column(
        DateTime,
        default=datetime.utcnow
    )