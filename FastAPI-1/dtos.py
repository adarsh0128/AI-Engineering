from pydantic import BaseModel

class product_model(BaseModel):
  id:int
  title:str
  price:int=0
  qty:int=0


# python -m venv env -- to create virtual environment
#  .env/scripts/activate -- to activate virtual environment
#  pip install "fastapi[standard]"  -- to install fastapi
# python .\main.py            --- TO run python file
#  fastapi dev .\main.py      --- to run fastapi server 