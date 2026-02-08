from fastapi import APIRouter, HTTPException
from typing import List
from .models import OrderCreate, Order
from .storage import create_order, get_pending, mark_processed

router = APIRouter()

@router.post("/orders", response_model=Order)
def create(payload: OrderCreate):
    return create_order(payload)

@router.get("/orders/pending", response_model=List[Order])
def pending():
    return get_pending()

@router.post("/orders/{order_id}/mark-processed")
def processed(order_id:str):
    ok = mark_processed(order_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    return {"ok":True}
