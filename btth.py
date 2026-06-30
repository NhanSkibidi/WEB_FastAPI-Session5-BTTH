from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
app = FastAPI()

products = [
    {"id": 1, "name": "Keyboard", "price": 500000},
    {"id": 2, "name": "Mouse", "price": 300000}
]
# Schema cho sản phẩm
class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)   # name không được rỗng
    price: float = Field(..., gt=0)       # price phải > 0

# API 1: Thêm sản phẩm
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    new_product = {
        "id": len(products) + 1,
        "name": product.name,
        "price": product.price
    }
    products.append(new_product)
    return {"message": "Product created successfully", "data": new_product}

# API 2: Lấy danh sách sản phẩm
@app.get("/products")
def get_products():
    return {"message": "List products", "data": products}

# API 3: Xóa sản phẩm
@app.delete("/products/{product_id}")
def delete_product(product_id: int):
    for p in products:
        if p["id"] == product_id:
            products.remove(p)
            return {"message": "Product deleted successfully"}
    raise HTTPException(status_code=404, detail="Product not found")
