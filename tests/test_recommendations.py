from src.recommendations import display_recommendations


def test_display_recommendations(capsys):
    display_recommendations()

    captured = capsys.readouterr()

    assert "PUBLIC CUSTOMER-SUPPORT BOT" in captured.out
    assert "PRIVATE ON-PREMISE TOOL" in captured.out
    assert "GPT-6 Luna" in captured.out
    assert "Meta Llama 4 Scout" in captured.out


def test_recommendations_contain_five_reasons(capsys):
    display_recommendations()

    captured = capsys.readouterr()

    assert "1. " in captured.out
    assert "2. " in captured.out
    assert "3. " in captured.out
    assert "4. " in captured.out
    assert "5. " in captured.out