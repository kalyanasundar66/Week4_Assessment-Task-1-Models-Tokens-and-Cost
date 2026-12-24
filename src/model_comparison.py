
"""
Compare major LLM families using official model documentation.
"""

import pandas as pd


def get_model_comparison():
    models = [
        {
            "Family": "GPT",
            "Owner": "OpenAI",
            "Representative Model": "GPT-5",
            "Weights": "Closed",
            "Context Window": "400K tokens",
            "Strengths": "Reasoning, coding, tool use, structured outputs",
            "Official Source": "https://developers.openai.com/api/docs/models/gpt-5"
        },
        {
            "Family": "Claude",
            "Owner": "Anthropic",
            "Representative Model": "Claude Opus 5.5",
            "Weights": "Closed",
            "Context Window": "1M tokens",
            "Strengths": "Long-context analysis, coding, knowledge work",
            "Official Source": "https://platform.claude.com/docs/en/models/overview"
        },
        {
            "Family": "Llama",
            "Owner": "Meta",
            "Representative Model": "Llama 4 Scout",
            "Weights": "Open-weight",
            "Context Window": "10M advertised input context",
            "Strengths": "Local deployment, customization, multimodal AI",
            "Official Source": "https://ai.meta.com/blog/llama-4-multimodal-intelligence/"
        },
        {
            "Family": "Gemini",
            "Owner": "Google",
            "Representative Model": "Gemini 3.8 Flash",
            "Weights": "Closed",
            "Context Window": "1,048,576 tokens",
            "Strengths": "Multimodal processing, long context, agentic workflows",
            "Official Source": "https://docs.cloud.google.com/gemini/platform/models/gemini/3-8-flash"
        }
    ]

    return pd.DataFrame(models)


def display_comparison():
    df = get_model_comparison()

    print("\n========== LLM FAMILY COMPARISON ==========\n")
    print(df.to_string(index=False))

    return df


if __name__ == "__main__":
    display_comparison()
