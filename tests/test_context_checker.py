
import pytest

from src.context_checker import (
    CONTEXT_WINDOWS,
    check_context,
    evaluate_context,
)


def test_context_checker_returns_five_rows():
    result = check_context()

    assert len(result) == 5


def test_all_current_samples_fit_all_windows():
    result = check_context()

    for window_name in CONTEXT_WINDOWS:
        assert (result[f"{window_name} Status"] == "FITS").all()


def test_context_usage_columns_exist():
    result = check_context()

    for window_name in CONTEXT_WINDOWS:
        assert f"{window_name} Used %" in result.columns
        assert f"{window_name} Remaining" in result.columns


def test_context_boundary():
    result = evaluate_context(8192, 8192)

    assert result["Status"] == "FITS"
    assert result["Used %"] == 100.0
    assert result["Remaining"] == 0


def test_context_exceeded():
    result = evaluate_context(8193, 8192)

    assert result["Status"] == "EXCEEDS"
    assert result["Remaining"] == 0


def test_negative_tokens_rejected():
    with pytest.raises(ValueError):
        evaluate_context(-1, 8192)


def test_invalid_token_type_rejected():
    with pytest.raises(TypeError):
        evaluate_context("100", 8192)


def test_invalid_context_limit_rejected():
    with pytest.raises(ValueError):
        evaluate_context(100, 0)

def test_invalid_context_limit_type_rejected():
    with pytest.raises(TypeError):
        evaluate_context(100, "8192")

def test_boolean_context_limit_rejected():
    with pytest.raises(TypeError):
        evaluate_context(100, True)
