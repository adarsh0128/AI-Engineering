from fastapi import FastAPI , Request
from dtos import product_model
app=FastAPI()


# L-2
# import fastapi

# print(fastapi.__version__)



#L-3
# from fastapi import FastAPI

# app=FastAPI()

# @app.get("/")
# def home():
#   return "Welcome Adarsh"

# @app.get("/about")
# def about():
#   return "Tis is 21 year old developer ADARSh"

# #L-4
from mockData import Products

# app=FastAPI()

@app.get("/get_products")
def products():
  return Products


# # path parameter
# @app.get("/product/{id}")
# def product(id:int):
#   for i in Products:
#     if i.get("id")==id:
#       return i

#   return {
#     "error":"Product not found"
#   }


# query parameter
# @app.get("/product")
# def hello(request:Request):
#   quey=dict(request.query_params)
#   return f"Hello {quey.get('name')} your age is {quey.get('age')}"

@app.post("/create_product")
def post(product:product_model):
  product_dict=product.model_dump()
  Products.append(product_dict)
  return Products

@app.put("/update_product/{id}")
def update(id:int,product:product_model):
  product_dict=product.model_dump()
  for i in Products:
    if i.get("id")==id:
      i.update(product_dict)
      return Products

  return {
    "error":"Product not found"
  }


@app.delete("/delete_product/{id}")
def delete(id:int):
  for i in Products:
    if i.get("id")==id:
      Products.remove(i)
      return Products

  return {
    "error":"Product not found"
  }
