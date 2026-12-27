import pytest

from chunker import chunk_text

def test_success_small_text():
    chunks = chunk_text('Hello world','test.md',35,2)
    assert chunks[0].text == 'Hello world'

def test_success_multiple_chunks():
    chunks = chunk_text('Hello world','test.md',5,2)
    assert [c.text for c in chunks] == ['Hello','lo wo','world']

def test_success_multiple_chunks2():
    chunks = chunk_text('Hello world','test.md',5,1)
    assert [c.text for c in chunks] == ['Hello','o wor','rld']
    assert [c.index for c in chunks] == [0,1,2]

def test_invalid_overlap_length():
    with pytest.raises(ValueError, match="Chunk size should be more than chunk overlap"):
        chunk_text('Hello world','test.md',5,10)