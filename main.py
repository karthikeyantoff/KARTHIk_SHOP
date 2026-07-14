import os
import django
from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.wsgi import WSGIMiddleware
from pydantic import BaseModel, Field
from django.db import connection

# 1. Initialize Django setup before importing models
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"
django.setup()

# 2. Import Django models and WSGI application
from shop.models import Product, Order
from core.wsgi import application as django_wsgi_app
import django.contrib.admin

# 3. Create FastAPI instance
app = FastAPI(
    title="Karthik Shop API Layer",
    description="A FastAPI backend integrated with Django ORM for e-commerce shop models.",
    version="1.0.0"
)

# 4. Django DB connection management
# Django automatically manages thread-local database connections inside FastAPI's thread pool.

# 5. Define Pydantic schemas
class OrderCreateSchema(BaseModel):
    product_id: int = Field(..., description="The ID of the product being purchased")
    customer_name: str = Field(..., min_length=1, description="Customer's full name")
    customer_email: str = Field(..., min_length=3, description="Customer's email address")
    quantity: int = Field(..., gt=0, description="Quantity must be greater than zero")

class LoginSchema(BaseModel):
    username: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)

# 6. Page Routing (HTML Deliveries)
@app.get("/")
def read_login():
    return FileResponse("templates/login.html")

@app.get("/home")
def read_home():
    return FileResponse("templates/index.html")

@app.get("/product/{id}")
def read_product_detail(id: int):
    # Check if product exists first to return proper 404 page if not found
    try:
        Product.objects.get(id=id)
        return FileResponse("templates/product_detail.html")
    except Product.DoesNotExist:
        raise HTTPException(status_code=404, detail="Product not found")

@app.get("/billing")
def read_billing():
    return FileResponse("templates/billing.html")

# 6.5 Auth API Endpoint
from django.contrib.auth import authenticate

@app.post("/api/login")
def login_user(login_data: LoginSchema):
    user = authenticate(username=login_data.username, password=login_data.password)
    if user is not None:
        if user.is_active:
            return {"success": True, "username": user.username}
        else:
            raise HTTPException(status_code=400, detail="Account is disabled")
    else:
        raise HTTPException(status_code=401, detail="Invalid username or password")

# 7. REST API Endpoints (Data Deliveries)
@app.get("/api/products")
def get_products():
    products = Product.objects.all().order_by('id')
    return [
        {
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "price": float(p.price),
            "image_url": p.image_url,
            "rating": float(p.rating),
            "num_reviews": p.num_reviews
        }
        for p in products
    ]

@app.get("/api/products/{id}")
def get_product_by_id(id: int):
    try:
        p = Product.objects.get(id=id)
        return {
            "id": p.id,
            "name": p.name,
            "description": p.description,
            "price": float(p.price),
            "image_url": p.image_url,
            "rating": float(p.rating),
            "num_reviews": p.num_reviews
        }
    except Product.DoesNotExist:
        raise HTTPException(status_code=404, detail=f"Product with ID {id} not found")

@app.post("/api/orders")
def create_new_order(order_payload: OrderCreateSchema):
    try:
        product_obj = Product.objects.get(id=order_payload.product_id)
    except Product.DoesNotExist:
        raise HTTPException(status_code=400, detail="Invalid Product ID. Product does not exist.")

    # Calculate total amount
    total_amount = product_obj.price * order_payload.quantity

    # Create Order using Django ORM
    order_obj = Order.objects.create(
        product=product_obj,
        customer_name=order_payload.customer_name,
        customer_email=order_payload.customer_email,
        quantity=order_payload.quantity,
        total_amount=total_amount
    )

    return {
        "success": True,
        "message": "Order placed successfully!",
        "order_id": order_obj.id,
        "total_amount": float(order_obj.total_amount)
    }

# 8. Mount Static Files
# Static files for the Django Admin panel (dynamically resolved path)
django_admin_static_path = os.path.join(os.path.dirname(django.contrib.admin.__file__), "static", "admin")
app.mount("/static/admin", StaticFiles(directory=django_admin_static_path), name="admin-static")

# Static files for the frontend (CSS, custom scripts)
app.mount("/static", StaticFiles(directory="static"), name="static")

# 9. Mount Django Admin panel (WSGI Integration)
app.mount("/admin", WSGIMiddleware(django_wsgi_app))
