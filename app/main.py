from fastapi import FastAPI, UploadFile, File
from app.parser import parse_logs
from app.database import engine, SessionLocal
from app.models import Base, Log

Base.metadata.create_all(bind = engine)

app = FastAPI()

@app.get("/")
def home():
    return {"message" : "AI Log Analyzer Running"}

@app.post("/upload-logs")
async def upload_logs(file: UploadFile = File(...)):
    content = await file.read()
    logs = content.decode("utf-8" , errors="ignore")
    logs = [line.strip() for line in logs.split("\n") if line.strip()]


    parsed_logs = parse_logs(logs)

    db = SessionLocal()
    for log in parsed_logs:
        if "timestamp" in log:
            db_log = Log(
                timestamp = log["timestamp"],
                level = log['level'],
                message = log['message']
            )
            db.add(db_log)
    db.commit()
    db.close()

    return {
        "message": "Logs are stored successfully",
        "total_logs": len(parsed_logs)
    }
