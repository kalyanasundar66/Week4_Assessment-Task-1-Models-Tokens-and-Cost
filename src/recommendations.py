
"""
Recommend models for public API and private deployment.

Recommendations are based on deployment requirements.
Actual model selection should consider current provider
specifications, pricing, latency and organizational policies.
"""


def get_recommendations():
    """Return model recommendations and their explanations."""

    return {
        "PUBLIC CUSTOMER-SUPPORT BOT": {
            "model": "GPT-6 Luna",
            "deployment": "Hosted API",
            "reasons": [
                "Hosted API avoids managing model-serving infrastructure.",
                "API integration can connect the model to customer-support systems.",
                "Tool calling can support workflows such as ticket lookup and order tracking.",
                "Input and output usage can be estimated using configurable pricing assumptions.",
                "Knowledge-base integration can support retrieval-augmented customer responses.",
            ],
            "considerations": [
                "Verify current provider pricing before estimating production costs.",
                "Review data privacy, retention and compliance requirements.",
                "Evaluate response quality, latency and availability before deployment.",
            ],
        },

        "PRIVATE ON-PREMISE TOOL": {
            "model": "Meta Llama 4 Scout",
            "deployment": "Self-managed infrastructure",
            "reasons": [
                "Open-weight availability supports organization-controlled deployment.",
                "Allows customization subject to the applicable model license.",
                "Supports multimodal text and image understanding.",
                "Can reduce dependence on external model API providers.",
                "Can be deployed within an organization's controlled infrastructure.",
            ],
            "considerations": [
                "Requires suitable compute and GPU infrastructure.",
                "The organization must manage security and model updates.",
                "Review the model license and hardware requirements before deployment.",
            ],
        },
    }


def display_recommendations():
    """Print recommendations for public and private deployments."""

    recommendations = get_recommendations()

    print("\n========== MODEL RECOMMENDATIONS ==========\n")

    for scenario, details in recommendations.items():

        print(scenario)
        print("-" * len(scenario))

        print(f"Recommended: {details['model']}")
        print(f"Deployment: {details['deployment']}\n")

        print("Reasons:")

        for number, reason in enumerate(
            details["reasons"], start=1
        ):
            print(f"{number}. {reason}")

        print("\nConsiderations:")

        for number, consideration in enumerate(
            details["considerations"], start=1
        ):
            print(f"{number}. {consideration}")

        print()


if __name__ == "__main__":
    display_recommendations()
