from fastapi import FastAPI
from model import Product
app=FastAPI()

products=[
    Product(id=1,name="mobile",description="This is a mobile phone",price=1000,quantity=10),
    Product(id=2,name="latop",description="This is a laptop",price=15000,quantity=10),
    Product(id=3,name="tablet",description="This is a tablet",price=8000,quantity=10),
    Product(id=77,name="VR box",description="This is a vr box ",price=1000,quantity=10)


]

@app.get("/")
def great():
    return "Server started....."

@app.get("/products")
def get_all_products():
    return products


@app.get("/product/{id}")
def get_product(id:int):
    for product in products:
        if product.id==id:
            return product

    return "product not found" 

@app.post("/products")
def add_product(product:Product):
    products.append(product)

    return product



    