from fastapi import APIRouter
from pydantic import BaseModel
from app.models.text_classifier import TextClassifier

router = APIRouter()
classifier = TextClassifier()

class TextRequest(BaseModel):
    text: str

class ClassifyResponse(BaseModel):
    topic: str
    confidence_topic: float
    needs_review_topic: bool

@router.post("/classify-question")
async def classify_question(request: TextRequest):
    result = classifier.classify_topic(request.text)
    
    return ClassifyResponse(
        topic=result["topic"],
        confidence_topic=result["confidence"],
        needs_review_topic=result["needs_review"]
    )