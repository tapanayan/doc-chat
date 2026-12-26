def chunk_text(text: str,chunk_size: int,chunk_overlap: int)->list[str]:
    if chunk_size <= chunk_overlap:
        raise ValueError("Chunk size should be more than chunk overlap")
    if len(text) <= chunk_size:
        return [text]
    else:
        chunk = text[:chunk_size]
        chunk_list=[chunk]
        remaining_text=text[chunk_size-chunk_overlap:]
        remaining_chunk_list = chunk_text(remaining_text,chunk_size,chunk_overlap)
        for sub_chunk in remaining_chunk_list:
            chunk_list.append(sub_chunk)
        return chunk_list