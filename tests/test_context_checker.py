
from src.context_checker import check_context


def test_context_checker_returns_five_rows():
    result = check_context()

    assert len(result) == 5


def test_all_current_samples_fit_both_windows():
    result = check_context()

    assert (result["8K Context"] == "FITS").all()
    assert (result["128K Context"] == "FITS").all()
