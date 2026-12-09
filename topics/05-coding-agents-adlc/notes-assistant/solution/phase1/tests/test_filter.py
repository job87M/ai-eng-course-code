import pytest

from notesbot.store import filter_chunks, load_chunks


def test_filters_by_source() -> None:
    assert {c["source"] for c in filter_chunks(load_chunks(), "support.md")} == {"support.md"}


def test_unknown_source_raises() -> None:
    with pytest.raises(ValueError):
        filter_chunks(load_chunks(), "nope.md")
