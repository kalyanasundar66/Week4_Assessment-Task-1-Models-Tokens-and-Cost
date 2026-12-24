
import pytest

from src.cost_estimator import (
    estimate_cost,
    estimate_cost_breakdown,
    calculate_monthly_cost,
)


def test_estimate_cost():
    result = estimate_cost(1_500_000, 400_000, 0.10, 0.50)
    assert result == pytest.approx(0.35)


def test_monthly_cost():
    result = calculate_monthly_cost()

    assert result["daily_cost_usd"] == pytest.approx(0.35)
    assert result["monthly_cost_usd"] == pytest.approx(10.50)

    assert result["monthly_input_tokens"] == 45_000_000
    assert result["monthly_output_tokens"] == 12_000_000


def test_negative_tokens_rejected():
    with pytest.raises(ValueError):
        estimate_cost(-100, 200, 0.10, 0.50)


def test_invalid_token_type_rejected():
    with pytest.raises(TypeError):
        estimate_cost("100", 200, 0.10, 0.50)


def test_negative_price_rejected():
    with pytest.raises(ValueError):
        estimate_cost(100, 200, -0.10, 0.50)


def test_zero_days_rejected():
    with pytest.raises(ValueError):
        calculate_monthly_cost(days=0)


def test_invalid_price_type_rejected():
    with pytest.raises(TypeError):
        estimate_cost(100, 200, "invalid", 0.50)


def test_infinite_price_rejected():
    with pytest.raises(ValueError):
        estimate_cost(100, 200, float("inf"), 0.50)


def test_nan_price_rejected():
    with pytest.raises(ValueError):
        estimate_cost(100, 200, float("nan"), 0.50)


def test_cost_breakdown():
    result = estimate_cost_breakdown(
        1_500_000,
        400_000,
        0.10,
        0.50,
    )

    assert result["input_cost_usd"] == pytest.approx(0.15)
    assert result["output_cost_usd"] == pytest.approx(0.20)
    assert result["total_cost_usd"] == pytest.approx(0.35)


def test_cost_per_chat():
    result = calculate_monthly_cost()

    assert result["cost_per_chat_usd"] == pytest.approx(0.00035)


def test_zero_chats_per_day():
    result = calculate_monthly_cost(chats_per_day=0)

    assert result["daily_cost_usd"] == 0
    assert result["monthly_cost_usd"] == 0


def test_invalid_boolean_token_count():
    with pytest.raises(TypeError):
        estimate_cost(True, 200, 0.10, 0.50)
