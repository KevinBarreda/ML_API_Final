from fastapi import FastAPI
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database import engine
from app.database import Base
from app.database import get_db

from app.schemas import Estudiante
from app.schemas import PrediccionResponse

from app.predictor import ejecutar_predicciones

from app import crud

# ==========================================
# Crear Base de Datos
# ==========================================

Base.metadata.create_all(bind=engine)

# ==========================================
# Crear aplicación
# ==========================================

app = FastAPI(

    title="API Machine Learning",

    description="Predicción de contratación y salario",

    version="1.0"

)

# ==========================================
# Inicio
# ==========================================

@app.get("/")
def inicio():

    return {

        "mensaje":"API funcionando correctamente"

    }

# ==========================================
# PREDICCIÓN
# ==========================================

@app.post(
    "/predict",
    response_model=PrediccionResponse
)
def predecir(
    estudiante: Estudiante,
    db: Session = Depends(get_db)
):

    resultado = ejecutar_predicciones(
        estudiante
    )

    registro = crud.crear_prediccion(

        db=db,

        datos=estudiante,

        clasificacion=resultado["resultado_clasificacion"],

        salario=resultado["salario_estimado"]

    )

    return registro

# ==========================================
# LISTAR TODO
# ==========================================

@app.get(
    "/predicciones",
    response_model=list[PrediccionResponse]
)
def listar(
    db: Session = Depends(get_db)
):

    return crud.obtener_predicciones(db)

# ==========================================
# BUSCAR POR ID
# ==========================================

@app.get(
    "/predicciones/{id}",
    response_model=PrediccionResponse
)
def obtener(
    id:int,
    db: Session = Depends(get_db)
):

    registro = crud.obtener_prediccion(
        db,
        id
    )

    if registro is None:

        raise HTTPException(

            status_code=404,

            detail="Predicción no encontrada"

        )

    return registro

# ==========================================
# ELIMINAR
# ==========================================

@app.delete("/predicciones/{id}")
def eliminar(
    id:int,
    db: Session = Depends(get_db)
):

    registro = crud.eliminar_prediccion(
        db,
        id
    )

    if registro is None:

        raise HTTPException(

            status_code=404,

            detail="Predicción no encontrada"

        )

    return {

        "mensaje":"Registro eliminado"

    }

# ==========================================
# ACTUALIZAR
# ==========================================

@app.put(
    "/predicciones/{id}",
    response_model=PrediccionResponse
)
def actualizar(

    id:int,

    estudiante:Estudiante,

    db:Session = Depends(get_db)

):

    resultado = ejecutar_predicciones(
        estudiante
    )

    registro = crud.actualizar_prediccion(

        db=db,

        id=id,

        datos=estudiante

    )

    if registro is None:

        raise HTTPException(

            status_code=404,

            detail="Registro no encontrado"

        )

    registro.resultado_clasificacion = resultado[
        "resultado_clasificacion"
    ]

    registro.salario_estimado = resultado[
        "salario_estimado"
    ]

    db.commit()

    db.refresh(registro)

    return registro