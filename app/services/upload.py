from fastapi import HTTPException,status
from app.utilities.utitility import createPath,extractedTextFromPDF, splitText, getEmbeddings, getCollection,generateAnswer


uploadFolderPath = "app/uploadedFiles"

def uploadFiles(file):
    try:
        if not file.filename.endswith(".pdf"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid file format, expected PDF."
            )
       
        filePath = createPath(uploadFolderPath, file.filename)
        with open(filePath, "wb") as f:
            f.write(file.file.read())
        
        
        extractedText = extractedTextFromPDF(filePath)
        
        
        dataChunks = splitText(extractedText)
        if dataChunks:
            dataChunks = [chunk for chunk in dataChunks if chunk.strip()]
            emdedings = getEmbeddings(dataChunks)

            collection = getCollection()
            metaDatas = [{"filename": file.filename} for _ in dataChunks]
            ids = [f"{file.filename}_{i}" for i in range(len(dataChunks))]

            collection.add(
            ids = ids,
            embeddings=emdedings,
            documents=dataChunks,
            metadatas=metaDatas
            )

            return {
            "message": "File Indexed successfully",
            "total_chunks":len(dataChunks)
        }
        else:
            raise HTTPException(                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to split text into chunks."
            )
    except HTTPException:
        # Re-raise HTTPExceptions as is
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An unexpected error occurred: {str(e)}"
        )

def askQuestions(questionPayload):
    try:
        question = questionPayload.question

        queryEmbedding = getEmbeddings(question);

        collection = getCollection()

        results = collection.query(
            query_embeddings=[queryEmbedding],
            n_results=3,
            where={"filename": questionPayload.filename} if questionPayload.filename else None
        )

        topChunks = results["documents"][0]

        if not topChunks:
            raise HTTPException(404, "No relevant chunks found.")
        
        # Combine chunks into context
        context = "\n\n".join(topChunks)

        # Generate LLM answer
        answer = generateAnswer(question, context)

        return {
            "answer": answer.get("answer")
        }

    except Exception as e:
        raise HTTPException(500, f"Failed to process question: {str(e)}")
        
