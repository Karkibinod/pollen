from fastapi import APIRouter, HTTPException
from ..models.schemas import RecommendationResponse
from ..services import reco_engine

router = APIRouter(prefix="/recommendations", tags=["recommendations"])


@router.get("/", response_model=RecommendationResponse)
def get_recommendations(user_id: str, location: str):
    result = reco_engine.get_recommendations(user_id=user_id, location=location)
    if not result:
        raise HTTPException(status_code=404, detail="No recommendations available")
    return result
