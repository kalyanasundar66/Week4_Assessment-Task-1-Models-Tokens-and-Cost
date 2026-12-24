
"""
Count tokens for five sample text types using tiktoken.

Note:
cl100k_base is a GPT-oriented tokenizer.
Other model families may produce different token counts.
"""

import pandas as pd
import tiktoken


ENCODING_NAME = "cl100k_base"
encoding = tiktoken.get_encoding(ENCODING_NAME)


SAMPLE_TEXTS = {
    "Sentence": (
        "Artificial intelligence is transforming the way businesses "
        "solve problems and serve customers."
    ),

    "Paragraph": (
        "Large language models are artificial intelligence systems "
        "trained on massive amounts of text data. They can understand "
        "instructions, generate responses, summarize documents and "
        "assist with programming. Businesses use these models for "
        "customer support, automation and information extraction."
    ),

    # Synthetic page-like sample made from 20 repetitions.
    "Synthetic Page": (
        "Large language models are powerful AI systems used across "
        "different industries. They process text and generate useful "
        "responses based on patterns learned during training. "
        "Businesses use AI for customer service, financial analysis, "
        "document processing and workflow automation. "
    ) * 20,

    "JSON": (
        '{"name": "Kalyan", "role": "AI Engineer", '
        '"skills": ["Python", "Machine Learning", "NLP"], '
        '"experience": 2, "location": "India"}'
    ),

    "Tamil": (
        "செயற்கை நுண்ணறிவு தொழில்நுட்பம் உலகை மாற்றி வருகிறது."
    ),
}


def count_tokens(text: str) -> int:
    """Return the number of tokens in a text string."""

    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    # encode_ordinary treats special-token-looking strings as normal text.
    return len(encoding.encode_ordinary(text))


def count_words(text: str) -> int:
    """
    Count whitespace-separated units.

    This is a simple word-count approximation, particularly for
    multilingual text and structured JSON.
    """

    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    return len(text.split())


def analyze_texts():
    """Calculate word counts, token counts and words-per-token ratios."""

    results = []

    for text_type, text in SAMPLE_TEXTS.items():

        words = count_words(text)
        tokens = count_tokens(text)

        words_per_token = words / tokens if tokens else 0.0

        results.append({
            "Text Type": text_type,
            "Words": words,
            "Tokens": tokens,
            "Words Per Token": round(words_per_token, 3),
        })

    dataframe = pd.DataFrame(results)

    print("\n========== TOKEN COUNT RESULTS ==========\n")
    print(dataframe.to_string(index=False))

    return dataframe


if __name__ == "__main__":
    analyze_texts()
