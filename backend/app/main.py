from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select
from uuid import uuid4
from .database import Base, engine, get_db
from .models import Shipment
from .schemas import ShipmentCreate, ShipmentOut

Base.metadata.create_all(bind=engine)
app = FastAPI(title="ParcelFlow API", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/v1/shipments", response_model=ShipmentOut, status_code=status.HTTP_201_CREATED)
def create_shipment(payload: ShipmentCreate, db: Session = Depends(get_db)):
    shipment = Shipment(
        tracking_code=f"PF-{uuid4().hex[:10].upper()}",
        recipient=payload.recipient.strip(),
        destination=payload.destination.strip(),
        status="CREATED",
    )
    db.add(shipment)
    db.commit()
    db.refresh(shipment)
    return shipment

@app.get("/api/v1/shipments/{tracking_code}", response_model=ShipmentOut)
def get_shipment(tracking_code: str, db: Session = Depends(get_db)):
    shipment = db.scalar(select(Shipment).where(Shipment.tracking_code == tracking_code))
    if not shipment:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return shipment
