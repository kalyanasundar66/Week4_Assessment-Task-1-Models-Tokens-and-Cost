
"""
Estimate LLM API costs.

Prices are USD per 1 million tokens.
"""

import math


TOKENS_PER_MILLION = 1_000_000

# GPT-6 Luna standard API pricing.
PRICE_IN = 0.10
PRICE_OUT = 0.50


def validate_token_count(value, field_name):
    """Validate that a token count is a non-negative integer."""

    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{field_name} must be an integer.")

    if value < 0:
        raise ValueError(f"{field_name} cannot be negative.")


def validate_price(value, field_name):
    """Validate that a price is a finite, non-negative number."""

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{field_name} must be a number.")

    if not math.isfinite(value) or value < 0:
        raise ValueError(
            f"{field_name} must be finite and non-negative."
        )


def estimate_cost(
    input_tokens,
    output_tokens,
    price_in,
    price_out,
):
    """
    Calculate total API cost.

    Args:
        input_tokens: Number of input tokens.
        output_tokens: Number of output tokens.
        price_in: USD per million input tokens.
        price_out: USD per million output tokens.

    Returns:
        Total estimated cost in USD.
    """

    validate_token_count(input_tokens, "input_tokens")
    validate_token_count(output_tokens, "output_tokens")

    validate_price(price_in, "price_in")
    validate_price(price_out, "price_out")

    input_cost = (
        input_tokens / TOKENS_PER_MILLION
    ) * price_in

    output_cost = (
        output_tokens / TOKENS_PER_MILLION
    ) * price_out

    return input_cost + output_cost


def calculate_monthly_cost(
    chats_per_day=1000,
    input_per_chat=1500,
    output_per_chat=400,
    price_in=PRICE_IN,
    price_out=PRICE_OUT,
    days=30,
):
    """Calculate daily and monthly token usage and API cost."""

    validate_token_count(chats_per_day, "chats_per_day")
    validate_token_count(input_per_chat, "input_per_chat")
    validate_token_count(output_per_chat, "output_per_chat")
    validate_token_count(days, "days")

    if days == 0:
        raise ValueError("days must be greater than zero.")

    validate_price(price_in, "price_in")
    validate_price(price_out, "price_out")

    daily_input = chats_per_day * input_per_chat
    daily_output = chats_per_day * output_per_chat

    monthly_input = daily_input * days
    monthly_output = daily_output * days

    daily_cost = estimate_cost(
        daily_input,
        daily_output,
        price_in,
        price_out,
    )

    monthly_cost = estimate_cost(
        monthly_input,
        monthly_output,
        price_in,
        price_out,
    )

    print("\n========== LLM COST ESTIMATION ==========\n")

    print(f"Chats per day: {chats_per_day:,}")
    print(f"Input tokens per day: {daily_input:,}")
    print(f"Output tokens per day: {daily_output:,}")

    print(f"\nMonthly input tokens: {monthly_input:,}")
    print(f"Monthly output tokens: {monthly_output:,}")

    print(f"\nInput price per 1M tokens: ${price_in}")
    print(f"Output price per 1M tokens: ${price_out}")

    print(f"\nDaily estimated cost: ${daily_cost:.4f}")
    print(f"Monthly estimated cost: ${monthly_cost:.2f}")

    return {
        "model": "GPT-6 Luna",
        "currency": "USD",
        "price_in_per_million": price_in,
        "price_out_per_million": price_out,
        "daily_input_tokens": daily_input,
        "daily_output_tokens": daily_output,
        "monthly_input_tokens": monthly_input,
        "monthly_output_tokens": monthly_output,
        "daily_cost_usd": round(daily_cost, 8),
        "monthly_cost_usd": round(monthly_cost, 8),
    }


if __name__ == "__main__":
    calculate_monthly_cost()
