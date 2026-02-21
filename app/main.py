from fastapi import FastAPI,HTTPException
from app.database import user_collection,products_collection
from app.schemas import  User,Product

app = FastAPI()


@app.get("/")
def home():
    return {"message":"Atlas User & Product API RUnning"}

@app.post("/users")
def create_user(user : User):
    db = user_collection.find_one({"email":user.email})
    if db:
        raise HTTPException(status_code=400, detail = "User already exists")

    user_collection.insert_one(user.model_dump())
    return user

@app.get("/users/{email}")
def get_user(email):
    user = user_collection.find_one({"email":email},{"_id":0})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user

@app.post("/products")
def create_product(product:Product):
    db = products_collection.find_one({"sku":product.sku})
    if db:
        raise HTTPException(status_code=400, detail="Product already exists")

    products_collection.insert_one(product.model_dump())
    return product

@app.get("/products/{sku}")
def get_product(sku : str):
    product = products_collection.find_one({"sku":sku},{"_id":0})
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return product
