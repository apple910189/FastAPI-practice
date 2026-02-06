from pydantic import BaseModel
from sqlalchemy import Column, Integer, Text

from database import Base


class HelloPgAdmin(Base):
    __tablename__ = "hello_pgadmin"

    id = Column(Integer, primary_key=True, index=True)
    message = Column(Text)


class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int

    # No need these __init__ after importing BaseModel
    # def __init__(self, id:int, name:str, description:str, price:float, quantity: int):
    #     self.id = id
    #     self.name = name
    #     self.description = description
    #     self.price = price
    #     self.quantity = quantity
