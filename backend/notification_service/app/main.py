
from fastapi import FastAPI

app = FastAPI()

@app.get("/notify")
def notify():
    return {"notification": "Заказ создан"}
