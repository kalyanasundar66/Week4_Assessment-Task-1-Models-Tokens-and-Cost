
"""
Count tokens for five different text formats.
"""

import tiktoken
import pandas as pd


# Initialize tokenizer
encoding = tiktoken.get_encoding("cl100k_base")


# Five sample texts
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

    "Page": (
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
    )
}


def count_tokens(text):
    tokens = encoding.encode(text)
    return len(tokens)


def count_words(text):
    return len(text.split())


def analyze_texts():

    results = []

    for text_type, text in SAMPLE_TEXTS.items():

        words = count_words(text)
        tokens = count_tokens(text)

        words_per_token = (
            words / tokens if tokens > 0 else 0
        )

        results.append({
            "Text Type": text_type,
            "Words": words,
            "Tokens": tokens,
            "Words Per Token": round(words_per_token, 3)
        })

    df = pd.DataFrame(results)

    print("\n========== TOKEN COUNT RESULTS ==========\n")
    print(df.to_string(index=False))

    return df


if __name__ == "__main__":
    analyze_texts()
