from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import models, schemas
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def inicio():
    return {"mensaje": "API de asignaturas funcionando"}

@app.post("/asignaturas", response_model=schemas.AsignaturaRespuesta, status_code=201)
def crear_asignatura(asignatura: schemas.AsignaturaCrear, db: Session = Depends(get_db)):

    horas_autonomas = (asignatura.creditos * 48) - asignatura.horas_presenciales

    if horas_autonomas < 10:
        raise HTTPException(
            status_code=400,
            detail="Las horas presenciales superan el límite permitido para el número de créditos."
        )

    if asignatura.creditos >= 5 or horas_autonomas > 120:
        nivel = "Avanzado"
    elif asignatura.creditos >= 3:
        nivel = "Intermedio"
    else:
        nivel = "Básico"

    nueva = models.Asignatura(
        nombre=asignatura.nombre,
        creditos=asignatura.creditos,
        horas_presenciales=asignatura.horas_presenciales,
        horas_autonomas=horas_autonomas,
        nivel_dificultad=nivel
    )

    db.add(nueva)
    db.commit()
    db.refresh(nueva)

    return nueva

@app.get("/asignaturas/resumen")
def resumen(db: Session = Depends(get_db)):

    asignaturas = db.query(models.Asignatura).all()
    resultado = []

    for a in asignaturas:
        total = round((a.horas_presenciales + a.horas_autonomas) / 16, 1)

        resultado.append({
            "id": a.id,
            "nombre": a.nombre,
            "creditos": a.creditos,
            "horas_presenciales": a.horas_presenciales,
            "horas_autonomas": a.horas_autonomas,
            "nivel_dificultad": a.nivel_dificultad,
            "total_horas_semanales": total
        })

    return resultado