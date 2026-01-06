from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
from datetime import datetime
import uvicorn,json

# ---------- יצירת אפליקציה ----------
app = FastAPI()

# ---------- תיקיית אחסון הקבצים ----------
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

METADATA_DIR = Path("metadata")
METADATA_DIR.mkdir(parents=True, exist_ok=True)

# ---------- ראוט בדיקה ----------
@app.get("/")
async def index():
    return {"message": "Server is running"}

# ---------- ראוט להעלאת קבצים ----------
@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    # מקבל קובץ ושומר בתיקיית UPLOAD_DIR
    # שומר metadata כאויביקט json בתקיית METADATA_DIR
    
    file_path = UPLOAD_DIR / file.filename
    metadata_path = METADATA_DIR / f"{file.filename}.json"

    #בדיקה אם הקובץ קיים
    # if file_path.exists():
    #     raise HTTPException(status_code=400, detail=f"File {file.filename} already exists")

    try:
        with file_path.open("wb") as f:
            content = await file.read()
            f.write(content)
        #יצירת metadata
        metadata = {
            "filename": file.filename,
            "size": file_path.stat().st_size,
            "uploaded_at": datetime.now().isoformat()
        }
        with metadata_path.open("w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=4)

        return JSONResponse(content={"message": f"File {file.filename} uploaded successfully"})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ---------- הרצת השרת ----------
if __name__ == "__main__":
    uvicorn.run("server:app", host="0.0.0.0", port=5000, reload=True)
