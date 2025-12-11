from pydantic import BaseModel


class ListQuery(BaseModel):
    name_contains: str | None = None
    tag_contains: str | None = None
    limit: int = 100

class EmbedUpsertRequest(BaseModel):
    file_id: str
    chunk_chars: int = 1200
    chunk_overlap: int = 150
    namespace: str = "mongodb-files"
    metadata: dict | None = None

class QueryRequest(BaseModel):
    namespace: str = "mongodb-files"
    top_k: int = 5
    filter: dict | None = None
    text: str
