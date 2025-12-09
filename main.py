from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

# Importations absolues corrigées (Résout l'erreur relative import)
import models 
import schemas
from database import engine, get_db

# Créer les tables si elles n'existent pas
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="VulnDetector Microservice", version="1.0.0")

# --- Fonctions CRUD ---
def create_vuln_class(db: Session, vuln_class: schemas.VulnClassCreate):
    # Logique de priorisation simple: si le score est > 0.7, on priorise le test.
    is_priority = vuln_class.risk_score > 0.7 
    
    db_item = models.VulnClass(
        class_name=vuln_class.class_name, 
        risk_score=vuln_class.risk_score, 
        is_priority=is_priority
    )
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# --- Endpoints de l'API ---
@app.post("/classes/", response_model=schemas.VulnClass)
def create_class_analysis(
    vuln_class: schemas.VulnClassCreate, 
    db: Session = Depends(get_db)
):
    """ Enregistre une classe analysée et détermine sa priorité. """
    existing_class = db.query(models.VulnClass).filter(models.VulnClass.class_name == vuln_class.class_name).first()
    if existing_class:
        raise HTTPException(status_code=400, detail="Class name already analyzed")
        
    return create_vuln_class(db=db, vuln_class=vuln_class)

@app.get("/priorities/", response_model=List[schemas.VulnClass])
def read_priority_classes(db: Session = Depends(get_db)):
    """ Récupère la liste des classes jugées prioritaires (le cœur du service). """
    priority_classes = db.query(models.VulnClass).filter(models.VulnClass.is_priority == True).all()
    return priority_classes