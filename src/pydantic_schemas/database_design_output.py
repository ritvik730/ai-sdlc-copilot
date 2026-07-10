from pydantic import BaseModel

class Entity(BaseModel):
    name: str
    attributes: list[str]

class Relationship(BaseModel):
    source: str
    target: str
    relation: str

class DatabaseDesignOutput(BaseModel):
    database_type: str
    entities: list[Entity]
    relationships: list[Relationship]
    indexing_strategy: list[str]