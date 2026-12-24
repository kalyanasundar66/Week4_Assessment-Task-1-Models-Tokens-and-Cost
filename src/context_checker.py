
"""
Check sample text against configurable context-window sizes.

The context sizes are comparison scenarios, not guarantees
about the capabilities of any specific model.
"""

import pandas as pd

from src.token_counter import SAMPLE_TEXTS, count_tokens


CONTEXT_WINDOWS = {
    "8K": 8 * 1024,
    "32K": 32 * 1024,
    "128K": 128 * 1024,
    "1M": 1024 * 1024,
}


def evaluate_context(tokens, limit):
    """Calculate context status, usage percentage and remaining tokens."""

    if isinstance(tokens, bool) or not isinstance(tokens, int):
        raise TypeError("tokens must be an integer.")

    if isinstance(limit, bool) or not isinstance(limit, int):
        raise TypeError("limit must be an integer.")

    if tokens < 0:
        raise ValueError("tokens cannot be negative.")

    if limit <= 0:
        raise ValueError("limit must be greater than zero.")

    return {
        "Status": "FITS" if tokens <= limit else "EXCEEDS",
        "Used %": round((tokens / limit) * 100, 3),
        "Remaining": max(limit - tokens, 0),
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

            evaluation = evaluate_context(tokens, limit)

            result[f"{window_name} Status"] = evaluation["Status"]
            result[f"{window_name} Used %"] = evaluation["Used %"]
            result[f"{window_name} Remaining"] = evaluation["Remaining"]

        results.append(result)

    dataframe = pd.DataFrame(results)

    print("\n========== CONTEXT WINDOW CHECK ==========\n")
    print(dataframe.to_string(index=False))

    return dataframe


if __name__ == "__main__":
    check_context()
