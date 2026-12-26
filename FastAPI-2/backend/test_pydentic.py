from pydantic import BaseModel

class Product(BaseModel):
    name: str
    price: float
    in_stock: bool=True

product_data = Product(name="Laptop", price=999.99, in_stock=True)

print(product_data)
print(product_data.model_dump_json())  # Output: Laptop