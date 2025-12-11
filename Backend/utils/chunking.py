
from typing import List
import textwrap

def naive_chunks(text: str, chunk_chars: int = 1200, overlap: int = 150) -> List[str]:
    if not text:
        return []
    chunks = []
    start = 0
    n = len(text)
    while start < n:
        end = min(start + chunk_chars, n)
        chunks.append(text[start:end])
        start = max(end - overlap, end)
    return [c.strip() for c in chunks if c.strip()]
