from fastapi import APIRouter, HTTPException, UploadFile, File, Form

from study_assistant.schemas.qa import (
    QAGenerationRequest,
    QAGenerationResponse,
    QAItem,
)
from study_assistant.services.file_service import extract_text_from_uploaded_file
from study_assistant.services.qa_service import generate_qa_pairs

# Create a router dedicated to QA-related endpoints
router = APIRouter(prefix="/qa", tags=["qa"])


@router.post("/generate", response_model=QAGenerationResponse)
def generate_qa(request: QAGenerationRequest) -> QAGenerationResponse:
    """
    Generate question-answer pairs from raw input text.

    Args:
        request: Input payload containing the source text and
                 the desired number of questions.

    Returns:
        A validated response model with generated QA pairs.
    """
    qa_pairs = generate_qa_pairs(request.text, request.num_questions)

    if not qa_pairs:
        raise HTTPException(
            status_code=400,
            detail="Unable to generate question-answer pairs from the provided text."
        )

    return QAGenerationResponse(
        qa_pairs=[QAItem(**item) for item in qa_pairs]
    )


@router.post("/generate-from-file", response_model=QAGenerationResponse)
async def generate_qa_from_file(
    file: UploadFile = File(...),
    num_questions: int = Form(3)
) -> QAGenerationResponse:
    """
    Generate question-answer pairs from an uploaded .txt or .pdf file.

    Args:
        file: Uploaded file.
        num_questions: Number of QA pairs to generate.

    Returns:
        A validated response model with generated QA pairs.

    Raises:
        HTTPException: If file parsing or QA generation fails.
    """
    try:
        text = await extract_text_from_uploaded_file(file)
        qa_pairs = generate_qa_pairs(text, num_questions)

        if not qa_pairs:
            raise HTTPException(
                status_code=400,
                detail="Unable to generate question-answer pairs from the uploaded file."
            )

        return QAGenerationResponse(
            qa_pairs=[QAItem(**item) for item in qa_pairs]
        )

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc