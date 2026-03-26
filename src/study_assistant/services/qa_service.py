import re
from typing import List, Dict


def split_text_into_sentences(text: str) -> List[str]:
    """
    Split a text into sentences using a simple regex.

    Args:
        text: Raw input text.

    Returns:
        A list of cleaned sentences.
    """
    # Split the text whenever we find punctuation followed by whitespace
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    cleaned_sentences = []

    for sentence in sentences:
        sentence = sentence.strip()

        # Keep only meaningful sentences
        if len(sentence) > 20:
            cleaned_sentences.append(sentence)

    return cleaned_sentences


def generate_qa_pairs(text: str, num_questions: int) -> List[Dict[str, str]]:
    """
    Generate a simple list of question-answer pairs from the input text.

    This is a first MVP version:
    - each selected sentence becomes the answer
    - the question is generated using a basic template

    Args:
        text: Source text.
        num_questions: Maximum number of QA pairs to generate.

    Returns:
        A list of dictionaries with 'question' and 'answer'.
    """
    sentences = split_text_into_sentences(text)

    if not sentences:
        return []

    qa_pairs = []

    # Use the first N valid sentences
    for index, sentence in enumerate(sentences[:num_questions], start=1):
        qa_pairs.append(
            {
                "question": f"What is the main idea of passage {index}?",
                "answer": sentence
            }
        )

    return qa_pairs