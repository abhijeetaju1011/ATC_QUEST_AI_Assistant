import uvicorn

if __name__ == "__main__":
    print("🚀 Starting ATC QUEST AI Learning Assistant...")
    print("📱 Open your browser and go to: http://localhost:8000")
    print("Press Ctrl+C to stop the server")
    
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )