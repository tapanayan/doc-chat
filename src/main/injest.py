from pathlib import Path
from chunker import chunk_text

document_source_root='/Users/tapanayan/Documents/codebase/docs-source'
def start_injestion():
    folder = Path(document_source_root)
    md_files = list(folder.rglob("*.md"))
    for source_file in md_files:
        print('File name:',source_file.absolute())
        text_chunks = chunk_text(source_file.read_text(),source_file.absolute())
        for text_chunk in text_chunks:
            print(text_chunk)

start_injestion()
