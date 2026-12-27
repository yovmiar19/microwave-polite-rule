"""Gate tests for the polite microwave rule entry."""

from main import LINE, check


def test_line_passes_gate():
    check(LINE)


def test_line_is_one_line_under_160():
    assert len(LINE) <= 160
    assert "\n" not in LINE
    assert LINE == LINE.strip()


def test_line_is_polite_and_specific():
    for detail in ("Please", "dearest colleague", "beeps", "whole floor"):
        assert detail in LINE


if __name__ == "__main__":
    test_line_passes_gate()
    test_line_is_one_line_under_160()
    test_line_is_polite_and_specific()
    print(f"all tests passed: {len(LINE)} chars")
