
"""
Recommend models for public and private deployment.
"""


def display_recommendations():

    recommendations = {
        "PUBLIC CUSTOMER-SUPPORT BOT": {
            "model": "GPT-6 Luna",
            "reasons": [
                "Hosted API removes the need to manage model-serving infrastructure.",
                "Designed for cost-sensitive, high-volume workloads.",
                "Supports function calling and API integration.",
                "Offers published input and output token pricing.",
                "Can integrate with company knowledge bases and support systems.",
            ],
        },

        "PRIVATE ON-PREMISE TOOL": {
            "model": "Meta Llama 4 Scout",
            "reasons": [
                "Downloadable weights enable organization-controlled deployment.",
                "Allows customization under the applicable model license.",
                "Supports multimodal text and image understanding.",
                "Reduces dependence on external model API providers.",
                "Requires suitable GPU infrastructure and security controls.",
            ],
        },
    }

    print("\n========== MODEL RECOMMENDATIONS ==========\n")

    for scenario, details in recommendations.items():

        print(scenario)
        print("-" * len(scenario))

        print(f"Recommended: {details['model']}\n")

        for number, reason in enumerate(
            details["reasons"], start=1
        ):
            print(f"{number}. {reason}")

        print()


if __name__ == "__main__":
    display_recommendations()
