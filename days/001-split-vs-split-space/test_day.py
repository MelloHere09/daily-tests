"""Day 1: split-vs-split-space

`str.split()` and `str.split(" ")` look the same. Write tests for three inputs where they give different results.
"""
import pytest

# split() with no argument splits on any run of whitespace and drops empty strings.
# split(" ") splits on every single space and keeps the empty strings between them.
CASES = [
    ("a  b", ["a", "b"], ["a", "", "b"]),          # two spaces in a row
    (" a b ", ["a", "b"], ["", "a", "b", ""]),     # leading and trailing space
    ("a\tb\nc", ["a", "b", "c"], ["a\tb\nc"]),     # tabs and newlines are not " "
    ("", [], [""]),                                # empty string
    ("   ", [], ["", "", "", ""]),                 # only spaces
]


@pytest.mark.parametrize("text, no_arg, one_space", CASES)
def test_split_differs(text, no_arg, one_space):
    assert text.split() == no_arg
    assert text.split(" ") == one_space
    assert no_arg != one_space


def test_same_when_single_spaces_only():
    # With exactly one space between words and none at the ends, they agree.
    assert "a b c".split() == "a b c".split(" ") == ["a", "b", "c"]


def test_maxsplit_keeps_rest():
    # maxsplit stops early; split() also strips leading whitespace from the rest.
    assert "  a  b  c".split(maxsplit=1) == ["a", "b  c"]
    assert "  a  b  c".split(" ", 1) == ["", " a  b  c"]
