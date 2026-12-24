from src.model_comparison import get_model_comparison, display_comparison


def test_model_comparison_returns_four_families():
    result = get_model_comparison()

    assert len(result) == 4
    assert "Family" in result.columns
    assert "Owner" in result.columns
    assert "Representative Model" in result.columns


def test_all_four_model_families_are_present():
    result = get_model_comparison()

    assert set(result["Family"]) == {
        "GPT",
        "Claude",
        "Llama",
        "Gemini",
    }


def test_display_comparison(capsys):
    result = display_comparison()

    captured = capsys.readouterr()

    assert len(result) == 4
    assert "LLM FAMILY COMPARISON" in captured.out