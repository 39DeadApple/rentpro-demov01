
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

from .db import engine, Base, SessionLocal
from .models import Vehicle

app = FastAPI(title="RentPro API")

if engine:
    Base.metadata.create_all(bind=engine)

def get_db():
    if not SessionLocal:
        raise RuntimeError("DATABASE_URL missing")
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/vehicles")
def list_vehicles(db: Session = Depends(get_db)):
    return db.query(Vehicle).all()

@app.post("/vehicles")
def create_vehicle(payload: dict, db: Session = Depends(get_db)):
    v = Vehicle(
        brand=payload.get("brand"),
        model=payload.get("model"),
        plate=payload.get("plate"),
        status=payload.get("status","available")
    )
    db.add(v)
    db.commit()
    db.refresh(v)
    return v

@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):
    count = db.query(Vehicle).count()
    return {"vehicles": count, "clients": 0, "contracts": 0, "blacklist": 0}

STATIC_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "static"))

if os.path.isdir(STATIC_DIR):
    app.mount("/", StaticFiles(directory=STATIC_DIR, html=True), name="static")

    @app.get("/{full_path:path}")
    def spa_fallback(full_path: str):
        return FileResponse(os.path.join(STATIC_DIR, "index.html"))
