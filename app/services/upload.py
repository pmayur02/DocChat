from fastapi import HTTPException,status
from app.utilities.utitility import createPath,extractedTextFromPDF, splitText


uploadFolderPath = "app/uploadedFiles"

def uploadFiles(file):
    try:
        # Check file extension
        if not file.filename.endswith(".pdf"):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid file format, expected PDF."
            )
        
        # Create file path and save PDF
        filePath = createPath(uploadFolderPath, file.filename)
        with open(filePath, "wb") as f:
            f.write(file.file.read())
        
        # Extract text from PDF
        extractedText = extractedTextFromPDF(filePath)
        
        # Split text into chunks
        dataChunks = splitText(extractedText)
        
        # Return result if chunks exist
        if dataChunks:
            return {
                "message": "File uploaded & processed successfully",
                "total_text_characters": len(extractedText),
                "total_chunks": len(dataChunks),
                "chunks_preview": dataChunks[:3]  # helpful debug preview
            }
        else:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Failed to split text into chunks."
            )
    
    except HTTPException:
        # Re-raise HTTPExceptions as is
        raise
    except Exception as e:
        # Catch any unexpected errors
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An unexpected error occurred: {str(e)}"
        )
    