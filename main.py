from fastapi import FastAPI
from routers.order_routes import order_router
from routers.auth_route import auth_router


app = FastAPI()
app.include_router(order_router)
app.include_router(auth_router)

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI is working!"}

