
def create_chunks(text, chunk_size=1000, overlap=200):
    """
    Divide text into smaller chunks with overlap.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and smaller than chunk_size")

    chunks = []

    start = 0
    text_length = len(text)

    while start < text_length:

        end = min(start + chunk_size, text_length)

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        # Move forward while maintaining overlap
        start += chunk_size - overlap

    return chunks


if __name__ == "__main__":

    sample_text = (
        "Artificial Intelligence is transforming technology. "
        "Machine Learning helps computers learn from data. "
        "Deep Learning uses neural networks to solve complex problems. "
    ) * 20

    chunks = create_chunks(
        sample_text,
        chunk_size=100,
        overlap=20
    )

    for index, chunk in enumerate(chunks, start=1):

        print(f"\nChunk {index}:")
        print(chunk)
