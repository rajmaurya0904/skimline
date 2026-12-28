"""Tests for skimline.summarizer."""

from skimline.summarizer import summarize


def test_summarize_first_three_sentences() -> None:
    assert summarize("a. b. c. d.") == "- a\n- b\n- c"


def test_summarize_fewer_than_three_sentences() -> None:
    assert summarize("a. b.") == "- a\n- b"


def test_summarize_empty_text() -> None:
    assert summarize("") == ""