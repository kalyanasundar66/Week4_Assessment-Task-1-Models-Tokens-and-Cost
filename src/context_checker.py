
"""
Check sample text against 8K and 128K context windows.
"""

import pandas as pd

from src.token_counter import SAMPLE_TEXTS, count_tokens


CONTEXT_WINDOWS = {
    "8K Context": 8 * 1024,
    "128K Context": 128 * 1024,
}


def check_context():
    """Return context-fit results for all sample texts."""

    results = []

    for text_type, text in SAMPLE_TEXTS.items():

        tokens = count_tokens(text)

        result = {
            "Text Type": text_type,
            "Tokens": tokens,
        }

        for window_name, limit in CONTEXT_WINDOWS.items():
            result[window_name] = (
                "FITS" if tokens <= limit else "EXCEEDS"
            )

        results.append(result)

    dataframe = pd.DataFrame(results)

    print("\n========== CONTEXT WINDOW CHECK ==========\n")
    print(dataframe.to_string(index=False))

    return dataframe


if __name__ == "__main__":
    check_context()
