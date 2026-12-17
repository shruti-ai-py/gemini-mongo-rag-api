import os
from pypdf import PdfReader
from google import genai
from dotenv import load_dotenv
import numpy as np
from database import document_chunks


load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def read_pdf_chunks(file_path: str):
    reader = PdfReader(file_path)

    # Goes through every page
    for page_num, page in enumerate(reader.pages, start=1):
        full_text = page.extract_text() or ""

        #  Cuts that page into 500-char chunks
        for i in range(0, len(full_text), 500):
            chunk = full_text[i : i + 500].strip()
           
            if chunk:
                print(f"Page {page_num}: {chunk[:40]}...")
                response = client.models.embed_content(
                            model = "gemini-embedding-001",
                            contents = chunk,
                            )  
                if response.embeddings:
                    vector = response.embeddings[0].values

                chunk_dict = {
                    "filename":os.path.basename(file_path),
                    "page": page_num ,
                    "text" : chunk ,
                    "embedding" : vector 
                    } 
                document_chunks.insert_one(chunk_dict)

def answer_question(question: str):
    chunks = list(document_chunks.find({},{"_id": 0}))
    if not chunks :
        return {
            "message":"Not Found Any Chunks"
        }
    
    best_score = -1 
    best_chunk = None

    q_response = client.models.embed_content(
                            model = "gemini-embedding-001",
                            contents = question,
                        )
    if q_response.embeddings:
        q_vec = np.array(q_response.embeddings[0].values)
    
    for chunk in chunks:
        c_vec = np.array(chunk["embedding"])
        score = np.dot(q_vec, c_vec) / (np.linalg.norm(q_vec)*np.linalg.norm(c_vec))
        if score > best_score:
            best_score = score
            best_chunk = chunk 

    if best_chunk == None:
        return{
            "message":"chunks are nothing matched"
        }
    combined_prompt = f"""
        Company Document : {best_chunk["text"]},
        User Question : {question}
        you are a strict company assistant. 
        Answer the Question only using the provided Company Document Content.
        if the answer is not in document, say  'I cannot find this information in the uploaded PDF.'
        Do not guess."""

    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = combined_prompt
    )
    return {
        "filename": best_chunk["filename"],
        "page" : best_chunk["page"] ,
        "answer" : response.text  
    }
