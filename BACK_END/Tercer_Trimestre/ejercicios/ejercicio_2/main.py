from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from schema import Vehiculo

app = FastAPI(
    title="Inventario de vehiculos",
    description="mi segundo ejercicio de FastAPI "
)

# dependencia para la conexión
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/vehiculos/buscar")
async def buscar_vehiculos(
    precio_max: float = None,
    anio_min: int = None,
    db: Session = Depends(get_db)
):

    query = db.query(Vehiculo)

    # filtro por precio
    if precio_max is not None:
        query = query.filter(Vehiculo.precio_alquiler <= precio_max)

    # filtro por año
    if anio_min is not None:
        query = query.filter(Vehiculo.modelo_anio >= anio_min)

    resultados = query.all()

    # si no hay resultados
    if len(resultados) == 0:
        raise HTTPException(
            status_code=404,
            detail="No hay vehiculos que cumplan con los criterios especificos"
        )

    return resultados