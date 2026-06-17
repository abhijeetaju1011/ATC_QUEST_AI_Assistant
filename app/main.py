from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from app.api import classify, moderate, insights, security

app = FastAPI(title="ATC QUEST AI Learning Assistant")

templates = Jinja2Templates(directory="app/templates")

app.include_router(classify.router, prefix="/api", tags=["Classify"])
app.include_router(moderate.router, prefix="/api", tags=["Moderate"])
app.include_router(insights.router, prefix="/api", tags=["Insights"])
app.include_router(security.router, prefix="/api", tags=["Security"])

@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})