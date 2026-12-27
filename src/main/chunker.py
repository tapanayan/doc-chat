from domain.models import Chunk
def chunk_text(text: str,source: str,chunk_size: int,chunk_overlap: int)->list[Chunk]:
    if chunk_size <= chunk_overlap:
        raise ValueError("Chunk size should be more than chunk overlap")
    if len(text) <= chunk_size:
        c = Chunk(text,source,0)
        return [c]
    else:
        chunk = text[:chunk_size]
        c = Chunk(chunk,source,0)
        chunk_list=[c]
        remaining_text=text[chunk_size-chunk_overlap:]
        remaining_chunk_list = chunk_text(remaining_text,source,chunk_size,chunk_overlap)
        i = 1;
        for sub_chunk in remaining_chunk_list:
            sub_chunk.index = i
            chunk_list.append(sub_chunk)
            i+=1
        return chunk_list