
from src.recommendations import (
    get_recommendations,
    display_recommendations,
)


def test_display_recommendations(capsys):
    display_recommendations()

    captured = capsys.readouterr()

    assert "PUBLIC CUSTOMER-SUPPORT BOT" in captured.out
    assert "PRIVATE ON-PREMISE TOOL" in captured.out
    assert "GPT-6 Luna" in captured.out
    assert "Meta Llama 4 Scout" in captured.out


def test_recommendations_contain_five_reasons():
    recommendations = get_recommendations()

    for details in recommendations.values():
        assert len(details["reasons"]) == 5


def test_recommendations_contain_considerations():
    recommendations = get_recommendations()

    for details in recommendations.values():
        assert len(details["considerations"]) >= 3


def test_public_recommendation_uses_hosted_api():
    recommendations = get_recommendations()

    public = recommendations["PUBLIC CUSTOMER-SUPPORT BOT"]

    assert public["deployment"] == "Hosted API"


def test_private_recommendation_uses_self_managed_infrastructure():
    recommendations = get_recommendations()

    private = recommendations["PRIVATE ON-PREMISE TOOL"]

    assert private["deployment"] == "Self-managed infrastructure"
