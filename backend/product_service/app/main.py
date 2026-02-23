from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Разрешаем запросы с фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # можно ограничить своим фронтендом
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

products = [
    {"id": 1, "name": "Холодильник", "price": 50000},
    {"id": 2, "name": "Телевизор", "price": 40000}
]

@app.get("/products")
def get_products():
    return products

