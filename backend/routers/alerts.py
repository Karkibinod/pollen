from fastapi import APIRouter

router = APIRouter(prefix="/alerts", tags=["alerts"])


@router.post("/send")
def send_alert(user_id: str, message: str):
    # Placeholder stub to simulate alert dispatch
    return {"sent": True, "user_id": user_id, "message": message}
