import os
import shutil
from fastapi import FastAPI,File,UploadFile,HTTPException
from pydantic import BaseModel
from rag_logic import read_pdf_chunks,answer_question

app = FastAPI()

UPLOAD_DIR = "uploads"
if not os.path.exists(UPLOAD_DIR):  
    os.mkdir(UPLOAD_DIR)           #create uploads folder if missing

@app.post("/upload-pdf")
def upload_file(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(
                            status_code = 404 ,
                            detail = "File Not Found"
                        )
    filename = str(file.filename) 
    file_path = os.path.join(UPLOAD_DIR, filename)
        
    if not filename:
        raise HTTPException(
            status_code = 404 ,
            detail = "File Not Found"
        )
    
    with open(file_path , "wb") as temp_name:
        shutil.copyfileobj(file.file,temp_name)

    read_pdf_chunks(file_path)
    
    return {
        "message": "File Uploaded Successfully",
        "filename": filename
    }

class QuestionRequest(BaseModel):
    question: str

@app.post("/ask-pdf")
def question_answer(request:QuestionRequest):
    return answer_question(request.question)

@app.get("/")
def home():
    return {
        "message": "File Uploaded API Running"
    }