from fastapi import APIRouter,UploadFile,File
from app.services.upload import uploadFiles

router = APIRouter()


@router.post("/upload")
def uploadFile(file:UploadFile = File(...)):
    uploadResponse = uploadFiles(file)
    return uploadResponse
    