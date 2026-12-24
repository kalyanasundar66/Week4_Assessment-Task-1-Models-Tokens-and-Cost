
"""
Task 1: Models, Tokens and Cost

Main execution file.
"""

from src.model_comparison import display_comparison
from src.token_counter import analyze_texts
from src.cost_estimator import calculate_monthly_cost
from src.context_checker import check_context
from src.recommendations import display_recommendations


def main():

    print("\n")
    print("=" * 60)
    print("TASK 1 - MODELS, TOKENS AND COST")
    print("=" * 60)

    # Task 1: Compare model families
    display_comparison()

    # Task 2: Count tokens
    token_results = analyze_texts()
    token_results.to_csv(
        "results/token_results.csv",
        index=False
    )

    # Task 3: Estimate API cost
    cost_results = calculate_monthly_cost()

    # Save cost results
    import json

    with open(
        "results/cost_results.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(cost_results, file, indent=4)

    # Task 4: Check context windows
    check_context()

    # Task 5: Display recommendations
    display_recommendations()

    print("\n")
    print("=" * 60)
    print("ALL TASKS COMPLETED SUCCESSFULLY")
    print("=" * 60)


if __name__ == "__main__":
    main()
