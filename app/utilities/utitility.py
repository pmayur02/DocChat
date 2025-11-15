import os
from PyPDF2 import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb
import requests
from app.config import API_URL,headers
from fastapi import HTTPException, status

def createPath(folderPath,fileName):
    newPath = os.path.join(folderPath,fileName)
    return newPath

def extractedTextFromPDF(filePath:str):
    reader = PdfReader(filePath)
    extractedText = ""

    for page in reader.pages:
        extractedText = page.extract_text() or ""

    return extractedText.strip()


def splitText(text, chunk_size=200):
    words = text.split()
    chunks = []
    current_chunk = []

    for word in words:
        current_chunk.append(word)
        if len(current_chunk) >= chunk_size:
            chunks.append(" ".join(current_chunk))
            current_chunk = []

    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


# convert chunks to embeddings (create embeddings)

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2",device="cpu")

def getEmbeddings(textChunks):
    return model.encode(textChunks).tolist()


# create or get chromadbCollection

chromaClient = chromadb.PersistentClient(path="app/vectorStore")

def getCollection(name ="documents"):
    return chromaClient.get_or_create_collection(
        name=name,
        metadata= {"hnsw:space" : "cosine"}
    )


def generateAnswer(question,context):
    prompt = f"Use the context to answer the question.\n\nContext:\n{context}\n\nQuestion: {question}\nAnswer:"

    payload = {
        "model":"meta-llama/Llama-3.1-8B-Instruct:novita",
        "messages":[
        {
            "role": "user",
            "content": prompt
        }
    ],
    }
    response = requests.post(API_URL, headers=headers, json=payload)
    print(response.json())

    
    if not response.json()["choices"][0]["message"]["content"]:
        HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Something went wrong!")

    answer = response.json()["choices"][0]["message"]["content"]
    
    return {"answer": answer}
