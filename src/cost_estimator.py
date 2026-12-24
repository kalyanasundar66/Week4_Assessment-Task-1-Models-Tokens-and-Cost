
"""
Estimate LLM API costs.

Prices are illustrative USD assumptions per 1 million tokens.
They are not verified current prices for any specific provider.
"""

import math


TOKENS_PER_MILLION = 1_000_000

# Illustrative pricing assumptions (USD per million tokens).
# Change these values when using verified provider pricing.
PRICE_IN = 0.10
PRICE_OUT = 0.50

MODEL_LABEL = "Illustrative pricing scenario"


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


def estimate_cost_breakdown(
    input_tokens,
    output_tokens,
    price_in=PRICE_IN,
    price_out=PRICE_OUT,
):
    """Calculate separate input, output and total API costs."""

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

    total_cost = input_cost + output_cost

    return {
        "input_cost_usd": input_cost,
        "output_cost_usd": output_cost,
        "total_cost_usd": total_cost,
    }


def estimate_cost(
    input_tokens,
    output_tokens,
    price_in=PRICE_IN,
    price_out=PRICE_OUT,
):
    """Return total estimated API cost in USD."""

    breakdown = estimate_cost_breakdown(
        input_tokens,
        output_tokens,
        price_in,
        price_out,
    )

    return breakdown["total_cost_usd"]


def calculate_monthly_cost(
    chats_per_day=1000,
    input_per_chat=1500,
    output_per_chat=400,
    price_in=PRICE_IN,
    price_out=PRICE_OUT,
    days=30,
):
    """Calculate per-chat, daily and monthly API usage and costs."""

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

    # Cost for one chat
    per_chat = estimate_cost_breakdown(
        input_per_chat,
        output_per_chat,
        price_in,
        price_out,
    )

    # Daily cost breakdown
    daily = estimate_cost_breakdown(
        daily_input,
        daily_output,
        price_in,
        price_out,
    )

    # Monthly cost breakdown
    monthly = estimate_cost_breakdown(
        monthly_input,
        monthly_output,
        price_in,
        price_out,
    )

    print("\n========== LLM COST ESTIMATION ==========\n")

    print(f"Scenario: {MODEL_LABEL}")
    print(f"Chats per day: {chats_per_day:,}")

    print("\nPricing assumptions per 1M tokens:")
    print(f"Input price: ${price_in:.4f}")
    print(f"Output price: ${price_out:.4f}")

    print("\nPer-chat cost:")
    print(f"Input cost: ${per_chat['input_cost_usd']:.8f}")
    print(f"Output cost: ${per_chat['output_cost_usd']:.8f}")
    print(f"Total cost: ${per_chat['total_cost_usd']:.8f}")

    print("\nDaily usage:")
    print(f"Input tokens: {daily_input:,}")
    print(f"Output tokens: {daily_output:,}")

    print("\nDaily cost:")
    print(f"Input cost: ${daily['input_cost_usd']:.4f}")
    print(f"Output cost: ${daily['output_cost_usd']:.4f}")
    print(f"Total cost: ${daily['total_cost_usd']:.4f}")

    print("\nMonthly usage:")
    print(f"Input tokens: {monthly_input:,}")
    print(f"Output tokens: {monthly_output:,}")

    print("\nMonthly cost:")
    print(f"Input cost: ${monthly['input_cost_usd']:.4f}")
    print(f"Output cost: ${monthly['output_cost_usd']:.4f}")
    print(f"Total cost: ${monthly['total_cost_usd']:.2f}")

    return {
        "model": MODEL_LABEL,
        "currency": "USD",
        "price_in_per_million": price_in,
        "price_out_per_million": price_out,
        "chats_per_day": chats_per_day,
        "days": days,
        "input_cost_per_chat_usd": round(
            per_chat["input_cost_usd"], 8
        ),
        "output_cost_per_chat_usd": round(
            per_chat["output_cost_usd"], 8
        ),
        "cost_per_chat_usd": round(
            per_chat["total_cost_usd"], 8
        ),
        "daily_input_tokens": daily_input,
        "daily_output_tokens": daily_output,
        "monthly_input_tokens": monthly_input,
        "monthly_output_tokens": monthly_output,
        "daily_input_cost_usd": round(
            daily["input_cost_usd"], 8
        ),
        "daily_output_cost_usd": round(
            daily["output_cost_usd"], 8
        ),
        "daily_cost_usd": round(
            daily["total_cost_usd"], 8
        ),
        "monthly_input_cost_usd": round(
            monthly["input_cost_usd"], 8
        ),
        "monthly_output_cost_usd": round(
            monthly["output_cost_usd"], 8
        ),
        "monthly_cost_usd": round(
            monthly["total_cost_usd"], 8
        ),
    }


if __name__ == "__main__":
    calculate_monthly_cost()
