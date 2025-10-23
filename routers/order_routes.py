from fastapi import APIRouter

order_router = APIRouter(
    prefix='/order'
)


@order_router.get('/')
def order_rout():
    return {'page':"Bu order sahifasi"}