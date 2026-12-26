import pytest

from chunker import chunk_text

def test_success_small_text():
    assert chunk_text('Hello world',35,2) == ['Hello world']

def test_success_multiple_chunks():
    assert chunk_text('Hello world',5,2) == ['Hello','lo wo','world']

def test_success_multiple_chunks2():
    assert chunk_text('Hello world',5,1) == ['Hello','o wor','rld']

def test_invalid_overlap_length():
    with pytest.raises(ValueError, match="Chunk size should be more than chunk overlap"):
        chunk_text('Hello world',5,10)