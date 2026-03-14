from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Item
from schemas import ItemResponse

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Items API",
    description="REST API menggunakan FastAPI + SQLAlchemy + SQLite",
    version="1.0.0",
)

@app.on_event("startup")
def seed_data():
    db: Session = next(get_db())
    if db.query(Item).count() == 0:
        sample_items = [
            Item(name="Tumbler", description="Tumbler 500ml", price=15000000.0, stock=10),
            Item(name="Kacamata", description="Kacamata Photocromic", price=350000.0, stock=50),
            Item(name="Backpack", description="Backpack Gunung", price=850000.0, stock=30),
        ]
        db.add_all(sample_items)
        db.commit()


@app.get("/items/", response_model=list[ItemResponse], summary="Ambil semua item")
def get_all_items(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """
    Mengambil daftar semua item dari database.

    - **skip**: jumlah item yang dilewati (pagination)
    - **limit**: jumlah maksimal item yang dikembalikan
    """
    items = db.query(Item).offset(skip).limit(limit).all()
    return items


@app.get("/items/{item_id}", response_model=ItemResponse, summary="Ambil item berdasarkan ID")
def get_item_by_id(item_id: int, db: Session = Depends(get_db)):
    """
    Mengambil satu item berdasarkan ID-nya.

    - **item_id**: ID unik dari item yang dicari
    """
    item = db.query(Item).filter(Item.id == item_id).first()
    if item is None:
        raise HTTPException(status_code=404, detail=f"Item dengan ID {item_id} tidak ditemukan")
    return item