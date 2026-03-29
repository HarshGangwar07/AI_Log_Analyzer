from fastapi import FastAPI, UploadFile, File
from app.parser import parse_logs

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

    return {
        "total_logs" : len(parsed_logs),
        "sample" : parsed_logs[:5]
    }
