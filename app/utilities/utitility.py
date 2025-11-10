import os
from PyPDF2 import PdfReader

def createPath(folderPath,fileName):
    newPath = os.path.join(folderPath,fileName)
    return newPath

def extractedTextFromPDF(filePath:str):
    reader = PdfReader(filePath)
    extractedText = ""

    for page in reader.pages:
        extractedText = page.extract_text() or ""

    return extractedText.strip()


def splitText(text, chunk_size=500):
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
