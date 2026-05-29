
from fastapi import APIRouter

router = APIRouter()



@router.post("/api/login")
def _api_login():

    return {
        "endpoint": "/api/login",
        "status": "working"
    }



@router.get("/api/users")
def _api_users():

    return {
        "endpoint": "/api/users",
        "status": "working"
    }

