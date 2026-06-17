from fastapi import APIRouter
from pydantic import BaseModel
from app.models.text_classifier import TextClassifier

router = APIRouter()
classifier = TextClassifier()

class ModerateRequest(BaseModel):
    text: str

class ModerateResponse(BaseModel):
    is_spam: bool
    is_toxic: bool
    confidence_spam: float
    confidence_toxic: float
    needs_review: bool

@router.post("/moderate")
async def moderate_content(request: ModerateRequest):
    spam_result = classifier.check_spam(request.text)
    toxic_result = classifier.check_toxic(request.text)
    
    return ModerateResponse(
        is_spam=spam_result["is_spam"],
        is_toxic=toxic_result["is_toxic"],
        confidence_spam=spam_result["confidence"],
        confidence_toxic=toxic_result["confidence"],
        needs_review=spam_result["needs_review"] or toxic_result["needs_review"]
    )