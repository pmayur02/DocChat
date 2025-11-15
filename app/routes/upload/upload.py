from fastapi import APIRouter,UploadFile,File
from app.services.upload import uploadFiles,askQuestions
from app.schemas.schema import Question

router = APIRouter(
    tags=["upload"]
)


@router.post("/upload")
def uploadFile(file:UploadFile = File(...)):
    uploadResponse = uploadFiles(file)
    return uploadResponse

@router.post("/ask")
def askQuestion(question:Question):
    answer = askQuestions(question)
    return answer;