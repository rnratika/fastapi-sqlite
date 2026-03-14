from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class ItemResponse(BaseModel):
    """
    Schema Pydantic untuk validasi output item.
    Digunakan sebagai response_model pada endpoint GET.
    """

    id: int = Field(..., description="ID unik item", example=1)
    name: str = Field(..., min_length=1, max_length=100, description="Nama item", example="Tumbler")
    description: Optional[str] = Field(None, max_length=500, description="Deskripsi item", example="Tumbler 500ml")
    price: float = Field(..., ge=0, description="Harga item (>= 0)", example=15000000.0)
    stock: int = Field(..., ge=0, description="Jumlah stok (>= 0)", example=10)
    created_at: Optional[datetime] = Field(None, description="Waktu item dibuat")

    @field_validator("price")
    @classmethod
    def price_must_be_positive(cls, v: float) -> float:
        if v < 0:
            raise ValueError("Harga tidak boleh negatif")
        return round(v, 2)

    @field_validator("name")
    @classmethod
    def name_must_not_be_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Nama item tidak boleh kosong")
        return v.strip()

    model_config = {
        "from_attributes": True,
    }