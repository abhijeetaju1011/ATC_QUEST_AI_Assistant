import os
import uvicorn

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    print("🚀 Starting ATC QUEST AI Learning Assistant...")
    print(f"📱 Server running on port {port}")
    uvicorn.run("app.main:app", host="0.0.0.0", port=port)