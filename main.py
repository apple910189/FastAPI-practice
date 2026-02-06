from fastapi import Depends, FastAPI
from pydantic import BaseModel
from sqlalchemy.orm import Session

from database import Base, engine
from deps import get_db
from models import HelloPgAdmin, Product

app = FastAPI()


@app.get("/")
def greet():
    return "Hello from fastapi-practice!"


products = [
    Product(id=1, name="Phone", description="Smart phone", price=100, quantity=2),
    Product(id=2, name="laptop", description="Gamming laptop", price=1999, quantity=6),
    Product(id=3, name="desk", description="wood desk", price=192, quantity=9),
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


@app.get("/product/{id}")
def get_product_by_id(id: int):
    for product in products:
        if product.id == id:
            return products[id - 1]
    return "Product not found"


@app.post("/products")  # signature 簽名 FastAPI / HTTP 的語境
def add_product(product: Product):
    products.append(product)
    return product


"""
RPC 的全名 Remote Procedure Call 遠端程序呼叫

add_product(product)
delete_product(id)
get_all_products()

POST /addProduct
POST /deleteProduct
GET  /getAllProducts
"""

# @app.put("/products")
# def update_product(id: int, product: Product):
#     for product in products:
#         if product.id == id:
#             products[id-1] = product
#             return "Product update suceessfully"
#     return "No product found"

"""
❌ 問題 1：product 這個名字被覆蓋了（致命）

你函式的參數是：

def update_product(id: int, product: Product):


但你在 for 迴圈裡又寫：

for product in products:


這代表什麼？

👉 參數的 product 被你直接蓋掉了

等於你在做這件事：
「使用者傳進來的新 product」
↓
被 for loop 裡的舊 product 覆寫
↓
你根本沒用到新的資料


這在 Python 裡是合法的
但在邏輯上是 大災難 ☠️

❌ 問題 2：products[id-1] 是錯誤假設
products[id-1] = product


你在假設：

id 從 1 開始

list 順序永遠跟 id 對齊

中間不會刪資料

但現實很快會變成：

id = 10
len(products) = 3


👉 IndexError 直接炸

❌ 問題 3：你找到的是 A，卻更新成 B

邏輯實際上是這樣：

for 舊商品 in products:
    如果 舊商品.id == id:
        用「舊商品」去覆蓋 products[id-1]


你不是在更新
你是在繞一圈，然後什麼也沒真正用到新資料 🤯
"""


@app.put("/products/{id}")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            product.id = id  # 保證一致
            products[i] = product
            return product
    return {"error": "Product not found"}


@app.delete("/products/{id}")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            deleted_product = products.pop(i)
            return deleted_product
    return {"error": "Product not found"}


Base.metadata.create_all(bind=engine)


# Pydantic schema
class HelloRequest(BaseModel):
    message1: str


@app.post("/hello")
def create_hello(req: HelloRequest, db: Session = Depends(get_db)):
    # 建立資料庫實例
    row = HelloPgAdmin(message=req.message1)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row


"""
寫法	                位置	            適合情境
/hello?message=xxx	    Query	           短訊息、測試
/hello/{message}	    Path	            資源識別、ID、短文字
/hello + Body	        Request Body	    正式 API、長文字、JSON
"""
