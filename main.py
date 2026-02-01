from fastapi import FastAPI
from models import Product
app = FastAPI()

@app.get("/")
def greet():
    return "Hello from fastapi-practice!"

products = [
    Product(id=1, name="Phone", description="Smart phone", price=100, quantity=2),
    Product(id=1, name="laptop", description="Gamming laptop", price=1999, quantity=6),
]

# "/" "/products" 不是「頁面」的概念，而是「路由（API 端點）」
@app.get("/products")
def get_all_products():
    return products

"""
你可以這樣想：
每一個 @app.get("...")
就是一個「門牌地址」
/ → 門口
/products → 倉庫
/users/123 → 某個房間
"""
