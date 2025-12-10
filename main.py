from fastapi import FastAPI
from modules import product

app = FastAPI()
@app.get("/")
def greet():
    return "Welcome FastAPI"

product_list = [
   product(id = 1,name = "Phone",description="Iphone 17pro",quality=10,price=10000),
   product(id=2,name="Laptop",description="Asus rtx 6050LI",quality=10,price=150000)
]

@app.get("/product")
def get_all():
    return product_list #[p.__dict__ for p in product_list]
    
@app.get("/product/{id}")
def product_get_by_id(id:int):
    for p in product_list:
        if p.id == id:
            return p.__dict__
    return {"error":"Not found"}

@app.post("/product")
def add_product(p:product):
    product_list.append(p)
    return {"Note":"Added Sucssefully"}

@app.put("/product/{id}")
def update_product(id:int,prod:product):
    for i in range(len(product_list)):
        if product_list[i].id == id:
            product_list[i] = prod
            return "Product Added"
        
    return "No Product Found"
    
@app.delete("/product/{id}")
def delete_prod(id:int):
    for i in range(len(product_list)):
        if product_list[i].id == id:
            del product_list[i]
    return "Product Deleted"

@app.get("\product\{id}")
def adv(id:int,pro:product):
    for i in range(len(product_list)):
        if product_list[i].id == id:
            product_list[i] = pro
            return {"Message":"Item added"}
    
    return {"Not found"}

    