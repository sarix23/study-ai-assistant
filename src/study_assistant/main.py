from fastapi import FastAPI

from study_assistant.api.routes.qa import router as qa_router

# Create the FastAPI application
app = FastAPI(
    title="Study Assistant API",
    version="0.1.0",
    description="API for generating study question-answer pairs from text"
)

# Include the QA router
app.include_router(qa_router)


@app.get("/")
def home() -> dict:
    """
    Health-check endpoint for the application.

    Returns:
        A simple status message.
    """
    return {"message": "Study Assistant API is running"}