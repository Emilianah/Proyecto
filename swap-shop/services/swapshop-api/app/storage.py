from typing import Dict, List
from datetime import datetime
import uuid
from .models import Order, OrderCreate

ORDERS: Dict[str, Order] = {}

def calc_total(order: OrderCreate):
    return sum(i.cantidad * i.precio_unitario for i in order.items)

def create_order(order: OrderCreate):
    oid = str(uuid.uuid4())
    new_order = Order(
        id=oid,
        cliente=order.cliente,
        items=order.items,
        total=calc_total(order),
        estado="PENDING",
        created_at=datetime.utcnow()
    )
    ORDERS[oid] = new_order
    return new_order

def get_pending():
    return [o for o in ORDERS.values() if o.estado == "PENDING"]

def mark_processed(order_id: str):
    if order_id in ORDERS:
        ORDERS[order_id].estado = "PROCESSED"
        return True
    return False
