
import runpy
from pathlib import Path

import pytest


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"


@pytest.mark.parametrize(
    "module_file",
    [
        "context_checker.py",
        "cost_estimator.py",
        "model_comparison.py",
        "recommendations.py",
        "token_counter.py",
    ],
)
def test_module_entry_point(module_file, capsys):
    """Test that each module runs successfully as a standalone script."""

    module_path = SRC_DIR / module_file

    runpy.run_path(
        str(module_path),
        run_name="__main__",
    )

    captured = capsys.readouterr()

    assert captured.out.strip()
