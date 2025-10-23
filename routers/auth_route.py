from fastapi import APIRouter

auth_router = APIRouter(
    prefix='/auth'
)


@auth_router.get('/')
def auth_route():
    return {'page':"Bu auth sahifasi"}