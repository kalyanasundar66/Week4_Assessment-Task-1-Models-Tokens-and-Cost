
"""
Estimate LLM API costs per day and per month.
"""


def estimate_cost(
    input_tokens,
    output_tokens,
    price_in,
    price_out
):
    """
    Prices are in USD per 1 million tokens.
    """

    input_cost = (input_tokens / 1_000_000) * price_in

    output_cost = (output_tokens / 1_000_000) * price_out

    total_cost = input_cost + output_cost

    return round(total_cost, 6)


def calculate_monthly_cost(
    chats_per_day=1000,
    input_per_chat=1500,
    output_per_chat=400,
    price_in=0.25,
    price_out=2.00,
    days=30
):

    daily_input = chats_per_day * input_per_chat
    daily_output = chats_per_day * output_per_chat

    monthly_input = daily_input * days
    monthly_output = daily_output * days

    daily_cost = estimate_cost(
        daily_input,
        daily_output,
        price_in,
        price_out
    )

    monthly_cost = estimate_cost(
        monthly_input,
        monthly_output,
        price_in,
        price_out
    )

    print("\n========== LLM COST ESTIMATION ==========\n")

    print(f"Chats per day: {chats_per_day}")
    print(f"Input tokens per day: {daily_input:,}")
    print(f"Output tokens per day: {daily_output:,}")

    print(f"\nMonthly input tokens: {monthly_input:,}")
    print(f"Monthly output tokens: {monthly_output:,}")

    print(f"\nInput price per 1M tokens: ${price_in}")
    print(f"Output price per 1M tokens: ${price_out}")

    print(f"\nDaily estimated cost: ${daily_cost:.4f}")
    print(f"Monthly estimated cost: ${monthly_cost:.2f}")

    return {
        "daily_input_tokens": daily_input,
        "daily_output_tokens": daily_output,
        "monthly_input_tokens": monthly_input,
        "monthly_output_tokens": monthly_output,
        "daily_cost_usd": daily_cost,
        "monthly_cost_usd": monthly_cost
    }


if __name__ == "__main__":
    calculate_monthly_cost()
