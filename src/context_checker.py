
"""
Check whether sample texts fit into context windows.
"""

from src.token_counter import SAMPLE_TEXTS, count_tokens


CONTEXT_WINDOWS = {
    "8K Context": 8192,
    "128K Context": 131072
}


def check_context():

    print("\n========== CONTEXT WINDOW CHECK ==========\n")

    for text_type, text in SAMPLE_TEXTS.items():

        tokens = count_tokens(text)

        print(f"\nText Type: {text_type}")
        print(f"Token Count: {tokens}")

        for window_name, limit in CONTEXT_WINDOWS.items():

            fits = tokens <= limit

            status = "FITS" if fits else "EXCEEDS"

            print(
                f"{window_name}: {status} "
                f"({tokens:,}/{limit:,})"
            )


if __name__ == "__main__":
    check_context()
