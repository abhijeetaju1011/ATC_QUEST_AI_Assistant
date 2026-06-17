from fastapi import APIRouter

router = APIRouter()

STUDENT_DATA = {
    1: {"name": "Abhijeet", "quiz_scores": {"Machine Learning": 0.45, "Data Structures": 0.85, "Python Basics": 0.95, "SQL": 0.30}},
    2: {"name": "Rahul", "quiz_scores": {"Machine Learning": 0.30, "Data Structures": 0.60, "Python Basics": 0.70, "SQL": 0.50}},
    3: {"name": "Priya", "quiz_scores": {"Machine Learning": 0.90, "Data Structures": 0.45, "Python Basics": 0.85, "SQL": 0.75}}
}

@router.get("/weak-topics/{student_id}")
async def get_weak_topics(student_id: int):
    if student_id not in STUDENT_DATA:
        return {"error": "Student not found"}
    
    student = STUDENT_DATA[student_id]
    weak_topics = []
    
    for topic, score in student["quiz_scores"].items():
        if score < 0.60:
            weak_topics.append({"topic": topic, "score": score, "gap": round(0.60 - score, 2)})
    
    weak_topics.sort(key=lambda x: x["score"])
    
    return {"student_id": student_id, "student_name": student["name"], "weak_topics": weak_topics}

@router.get("/recommendations/{student_id}")
async def get_recommendations(student_id: int):
    if student_id not in STUDENT_DATA:
        return {"error": "Student not found"}
    
    student = STUDENT_DATA[student_id]
    recommendations = []
    
    for topic, score in student["quiz_scores"].items():
        if score < 0.60:
            gap_percent = round((0.60 - score) * 100)
            recommendations.append({
                "topic": topic,
                "priority": "High" if score < 0.40 else "Medium",
                "reason": f"Aapka score {score*100:.0f}% hai, jo {gap_percent}% kam hai. Pehle ye topic strong karein."
            })
    
    return {"student_id": student_id, "student_name": student["name"], "recommendations": recommendations[:3]}