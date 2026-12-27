from dataclasses import dataclass
@dataclass
class Chunk:
    """Chunk object to be used for vector db storage"""
    text: str
    source: str
    index: int