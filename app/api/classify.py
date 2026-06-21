from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.models.text_classifier import TextClassifier

# Router create karo
router = APIRouter()

# Classifier ka ek instance (object) banao
classifier = TextClassifier()

# Request body ka format define karo
class TextRequest(BaseModel):
    text: str

# Response body ka format define karo
class ClassifyResponse(BaseModel):
    topic: str
    confidence_topic: float
    needs_review_topic: bool

@router.post("/classify-question", response_model=ClassifyResponse)
async def classify_question(request: TextRequest):
    """
    Is API se aap kisi bhi question ko classify kar sakte hain.
    
    - **doubt**: Agar question mein doubt hai (how, what, why, etc.)
    - **assignment**: Agar question assignment se related hai
    - **admin**: Agar question admin se related hai (exam, schedule, fee, etc.)
    - **other**: Agar kuch match nahi hota
    
    Returns:
        - topic: classified topic
        - confidence_topic: confidence score (0 to 1)
        - needs_review_topic: agar confidence low hai toh True
    """
    
    # Input validate karo
    if not request.text or len(request.text.strip()) == 0:
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    # Classify karo
    result = classifier.classify_topic(request.text)
    
    # Response return karo
    return ClassifyResponse(
        topic=result["topic"],
        confidence_topic=result["confidence"],
        needs_review_topic=result["needs_review"]
    )