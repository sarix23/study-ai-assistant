from io import BytesIO

from fastapi import UploadFile
from pypdf import PdfReader


SUPPORTED_EXTENSIONS = (".txt", ".pdf")


def validate_supported_file(file: UploadFile) -> None:
    """
    Validate that the uploaded file has a supported extension.

    Supported formats:
    - .txt
    - .pdf

    Args:
        file: Uploaded file received by FastAPI.

    Raises:
        ValueError: If the file is missing or unsupported.
    """
    if not file.filename:
        raise ValueError("The uploaded file must have a valid filename.")

    lower_name = file.filename.lower()

    if not lower_name.endswith(SUPPORTED_EXTENSIONS):
        raise ValueError("Only .txt and .pdf files are supported.")


async def read_txt_file(file: UploadFile) -> str:
    """
    Read and decode the content of an uploaded text file.

    Args:
        file: Uploaded .txt file.

    Returns:
        The decoded text content.

    Raises:
        ValueError: If the file is empty or cannot be decoded.
    """
    content = await file.read()

    if not content:
        raise ValueError("The uploaded file is empty.")

    try:
        decoded_content = content.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("The text file must be UTF-8 encoded.") from exc

    if not decoded_content.strip():
        raise ValueError("The uploaded text file contains no usable text.")

    return decoded_content


async def read_pdf_file(file: UploadFile) -> str:
    """
    Extract text from an uploaded PDF file.

    Args:
        file: Uploaded .pdf file.

    Returns:
        A single string containing the extracted text from all pages.

    Raises:
        ValueError: If the file is empty, unreadable, or contains no extractable text.
    """
    content = await file.read()

    if not content:
        raise ValueError("The uploaded PDF file is empty.")

    try:
        pdf_stream = BytesIO(content)
        reader = PdfReader(pdf_stream)
    except Exception as exc:
        raise ValueError("The PDF file could not be opened.") from exc

    extracted_pages = []

    for page in reader.pages:
        page_text = page.extract_text() or ""

        # Keep only pages with some meaningful text
        if page_text.strip():
            extracted_pages.append(page_text.strip())

    if not extracted_pages:
        raise ValueError(
            "No extractable text was found in the PDF. "
            "It may be a scanned document or image-based PDF."
        )

    return "\n\n".join(extracted_pages)


async def extract_text_from_uploaded_file(file: UploadFile) -> str:
    """
    Read text from a supported uploaded file.

    Args:
        file: Uploaded file (.txt or .pdf).

    Returns:
        Extracted text content.

    Raises:
        ValueError: If the file format is unsupported.
    """
    validate_supported_file(file)

    filename = file.filename
    if filename is None:
        raise ValueError("The uploaded file must have a valid filename.")
    lower_name = filename.lower()

    if lower_name.endswith(".txt"):
        return await read_txt_file(file)

    if lower_name.endswith(".pdf"):
        return await read_pdf_file(file)

    raise ValueError("Unsupported file format.")