from domain.models import Chunk
def chunk_text(text: str,source: str,chunk_size: int=100,chunk_overlap: int=20)->list[Chunk]:
    if chunk_size <= chunk_overlap:
        raise ValueError("Chunk size should be more than chunk overlap")
    if len(text) <= chunk_size:
        c = Chunk(text,source,0)
        return [c]
    else:
        start_index=0
        end_index=chunk_size
        i=0
        chunk_list=[]
        while 1:
            chunk_text=text[start_index:end_index]
            c=Chunk(text=chunk_text,source=source,index=i)
            chunk_list.append(c)
            if end_index>=len(text):
                break
            i+=1
            start_index=end_index-chunk_overlap
            end_index=start_index+chunk_size
        return chunk_list