
"""
Compare representative models from major LLM families.

Specifications are model-specific, not family-wide guarantees.
"""

import pandas as pd


MODELS = [
    {
        "Family": "GPT",
        "Owner": "OpenAI",
        "Representative Model": "GPT-6 Luna",
        "Model ID": "gpt-6-luna",
        "Weights": "Closed",
        "Context Window": "1,050,000 tokens",
        "Strengths": "Cost efficiency, API integration, tool calling",
        "Official Source": (
            "https://developers.openai.com/api/docs/models/gpt-6-luna"
        ),
    },
    {
        "Family": "Claude",
        "Owner": "Anthropic",
        "Representative Model": "Claude Opus 5.5",
        "Model ID": "claude-opus-5-5",
        "Weights": "Closed",
        "Context Window": "1,000,000 tokens",
        "Strengths": "Long-context analysis, coding, reasoning",
        "Official Source": (
            "https://platform.claude.com/docs/en/models/overview"
        ),
    },
    {
        "Family": "Llama",
        "Owner": "Meta",
        "Representative Model": "Llama 4 Scout",
        "Model ID": "Llama-4-Scout",
        "Weights": "Open-weight",
        "Context Window": "10M advertised; 256K trained",
        "Strengths": "Local deployment, multimodal AI, customization",
        "Official Source": (
            "https://ai.meta.com/blog/llama-4-multimodal-intelligence/"
        ),
    },
    {
        "Family": "Gemini",
        "Owner": "Google",
        "Representative Model": "Gemini 3.8 Flash",
        "Model ID": "gemini-3.8-flash",
        "Weights": "Closed",
        "Context Window": "1,048,576 tokens",
        "Strengths": "Multimodal processing, coding, agentic workflows",
        "Official Source": (
            "https://docs.cloud.google.com/gemini/platform/models/gemini-3-8-flash"
        ),
    },
]


def get_model_comparison():
    """Return model comparison data as a pandas DataFrame."""
    return pd.DataFrame(MODELS)


def display_comparison():
    """Print the model comparison table."""
    comparison = get_model_comparison()

    print("\n========== LLM FAMILY COMPARISON ==========\n")
    print(comparison.to_string(index=False))

    return comparison


if __name__ == "__main__":
    display_comparison()
