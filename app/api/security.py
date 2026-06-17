from fastapi import APIRouter
from app.models.login_checker import LoginChecker

router = APIRouter()
login_checker = LoginChecker()

# Login logs load karo
login_checker.load_login_logs()

@router.get("/suspicious-logins")
async def get_suspicious_logins():
    try:
        suspicious = login_checker.check_suspicious_logins()
        return {
            "suspicious_logins": suspicious,
            "count": len(suspicious)
        }
    except Exception as e:
        return {"error": str(e)}

@router.get("/login-stats")
async def get_login_stats():
    try:
        stats = login_checker.get_suspicious_stats()
        return stats
    except Exception as e:
        return {"error": str(e)}