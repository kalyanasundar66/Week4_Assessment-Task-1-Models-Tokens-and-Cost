
import pytest

from src.token_counter import (
    SAMPLE_TEXTS,
    count_tokens,
    count_words,
    analyze_texts,
)


def test_token_count_is_positive():
    assert count_tokens("Hello world") > 0


def test_empty_text_has_zero_tokens():
    assert count_tokens("") == 0


def test_word_count():
    assert count_words("Hello world Python") == 3


def test_invalid_text_rejected():
    with pytest.raises(TypeError):
        count_tokens(123)


def test_five_sample_texts():
    assert len(SAMPLE_TEXTS) == 5


def test_analysis_returns_five_rows():
    result = analyze_texts()

    assert len(result) == 5
    assert "Words Per Token" in result.columns
    
def test_invalid_word_count_input_rejected():
    with pytest.raises(TypeError):
        count_words(123)
