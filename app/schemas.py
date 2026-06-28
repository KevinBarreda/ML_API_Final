from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class Estudiante(BaseModel):

    age: int

    gender: str

    cgpa: float

    branch: str

    college_tier: str

    attendance_percentage: float

    backlogs: int

    study_hours_per_day: float

    coding_skill_score: float

    aptitude_score: float

    logical_reasoning_score: float

    certifications_count: int

    projects_count: int

    github_repos: int

    internships_count: int

    communication_skill_score: float

    mock_interview_score: float

    extracurricular_score: float

    leadership_score: float

    volunteer_experience: str


class PrediccionResponse(Estudiante):

    id: int

    resultado_clasificacion: Optional[str] = None

    salario_estimado: Optional[float] = None

    fecha: datetime

    class Config:
        from_attributes = True