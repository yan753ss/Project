
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
orders = []

class Order(BaseModel):
    product_id: int
    quantity: int

@app.post("/order")
def create_order(order: Order):
    orders.append(order.dict())
    return {"status": "order created", "order": order}
