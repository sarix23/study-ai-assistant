from typing import List
from pydantic import BaseModel, Field


class QAGenerationRequest(BaseModel):
    """
    Request body for question-answer generation.
    The client sends a text and optionally the number of questions to generate.
    """
    text: str = Field(
        ...,
        min_length=20,
        description="Source text used to generate question-answer pairs"
    )
    num_questions: int = Field(
        3,
        ge=1,
        le=10,
        description="Number of question-answer pairs to generate"
    )


class QAItem(BaseModel):
    """
    Single question-answer pair returned by the API.
    """
    question: str
    answer: str


class QAGenerationResponse(BaseModel):
    """
    Response body containing a list of generated question-answer pairs.
    """
    qa_pairs: List[QAItem]