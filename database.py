import os
from dotenv import load_dotenv
from pymongo import MongoClient


load_dotenv() 

mongo_client = MongoClient(os.getenv("MONGODB_URI")) 
db = mongo_client["gemini_rag_db"]
document_chunks = db["rag_chunks"]

try:
    mongo_client.admin.command("ping")
    print("Connected to MongoDB!")

except:
    print("my password or api has a error")
        
