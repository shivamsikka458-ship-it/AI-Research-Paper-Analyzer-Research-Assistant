
import re


def clean_text(text):
    """
    Clean extracted PDF text by removing
    unnecessary whitespace and formatting noise.
    """

    # Remove null characters
    text = text.replace("\x00", "")

    # Join words broken by PDF line wrapping
    text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", text)

    # Replace line breaks and tabs with spaces
    text = re.sub(r"[\n\r\t]+", " ", text)

    # Remove multiple spaces
    text = re.sub(r"\s+", " ", text)

    # Remove spaces before punctuation
    text = re.sub(r"\s+([.,;:!?])", r"\1", text)

    return text.strip()


if __name__ == "__main__":

    sample_text = """
    Artificial Intelligence
    is changing the world.

    Machine Learning    is a
    part of AI.
    """

    cleaned = clean_text(sample_text)

    print("Original Text:")
    print(sample_text)

    print("\nCleaned Text:")
    print(cleaned)
