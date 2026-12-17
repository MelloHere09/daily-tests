"""Example: what a finished day looks like.

Prompt: `list.reverse()` and `reversed()` both reverse a list. Write tests that
show how they differ.
"""

from hypothesis import given
from hypothesis import strategies as st


def test_reverse_changes_the_list_and_returns_none():
    items = [1, 2, 3]
    result = items.reverse()
    assert result is None  # the classic trap: x = items.reverse() gives None
    assert items == [3, 2, 1]


def test_reversed_leaves_the_list_alone():
    items = [1, 2, 3]
    out = list(reversed(items))
    assert out == [3, 2, 1]
    assert items == [1, 2, 3]


def test_reversed_is_a_one_time_iterator():
    it = reversed([1, 2, 3])
    assert list(it) == [3, 2, 1]
    assert list(it) == []  # a second pass gives nothing


@given(st.lists(st.integers()))
def test_both_give_the_same_order(items):
    copy = items.copy()
    copy.reverse()
    assert copy == list(reversed(items))
