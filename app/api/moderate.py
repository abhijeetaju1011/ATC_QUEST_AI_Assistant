from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.models.text_classifier import TextClassifier

# Router create karo
router = APIRouter()

# Classifier ka ek instance (object) banao
classifier = TextClassifier()

# Request body ka format define karo
class ModerateRequest(BaseModel):
    text: str

# Response body ka format define karo
class ModerateResponse(BaseModel):
    is_spam: bool
    is_toxic: bool
    confidence_spam: float
    confidence_toxic: float
    needs_review: bool

@router.post("/moderate", response_model=ModerateResponse)
async def moderate_content(request: ModerateRequest):
    """
    Is API se aap kisi bhi text ko spam aur toxic content ke liye check kar sakte hain.
    
    **Spam Detection:**
    - 2+ spam keywords → SPAM (Confidence: 90%)
    - 1 spam keyword → SUSPICIOUS (Confidence: 60%) → Needs Review
    - 0 spam keywords → NOT SPAM (Confidence: 95%)
    
    **Toxic Detection:**
    - 1+ toxic keywords → TOXIC (Confidence: 85%)
    - 0 toxic keywords → SAFE (Confidence: 95%)
    
    Returns:
        - is_spam: True/False
        - is_toxic: True/False
        - confidence_spam: Spam confidence score (0 to 1)
        - confidence_toxic: Toxic confidence score (0 to 1)
        - needs_review: Agar confidence low hai toh True
    """
    
    # Input validate karo
    if not request.text or len(request.text.strip()) == 0:
        raise HTTPException(status_code=400, detail="Text cannot be empty")
    
    # Spam check karo
    spam_result = classifier.check_spam(request.text)
    
    # Toxic check karo
    toxic_result = classifier.check_toxic(request.text)
    
    # Response return karo
    return ModerateResponse(
        is_spam=spam_result["is_spam"],
        is_toxic=toxic_result["is_toxic"],
        confidence_spam=spam_result["confidence"],
        confidence_toxic=toxic_result["confidence"],
        needs_review=spam_result["needs_review"] or toxic_result["needs_review"]
    )