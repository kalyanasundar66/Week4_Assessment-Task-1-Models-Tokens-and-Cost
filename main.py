
"""
Task 1: Models, Tokens and Cost.

Main application entry point.
"""

import json
from pathlib import Path

from src.model_comparison import display_comparison
from src.token_counter import analyze_texts
from src.cost_estimator import calculate_monthly_cost
from src.context_checker import check_context
from src.recommendations import display_recommendations


PROJECT_ROOT = Path(__file__).resolve().parent
RESULTS_DIR = PROJECT_ROOT / "results"


def main():

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    print("\n" + "=" * 60)
    print("TASK 1 - MODELS, TOKENS AND COST")
    print("=" * 60)

    # 1. Compare LLM families.
    display_comparison()

    # 2. Analyze token usage.
    token_results = analyze_texts()

    token_results.to_csv(
        RESULTS_DIR / "token_results.csv",
        index=False,
    )

    # 3. Estimate API costs.
    cost_results = calculate_monthly_cost()

    with open(
        RESULTS_DIR / "cost_results.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            cost_results,
            file,
            indent=4,
            ensure_ascii=False,
            allow_nan=False,
        )

    # 4. Check context-window limits.
    context_results = check_context()

    context_results.to_csv(
        RESULTS_DIR / "context_results.csv",
        index=False,
    )

    # 5. Display deployment recommendations.
    display_recommendations()

    print("\n" + "=" * 60)
    print("ALL TASKS COMPLETED SUCCESSFULLY")
    print(f"Results saved in: {RESULTS_DIR}")
    print("=" * 60)


if __name__ == "__main__":
    main()
