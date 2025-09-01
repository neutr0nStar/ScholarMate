from sqlmodel import SQLModel, Field

class PaperModel(SQLModel, table=True):
    id: str = Field(description="Unique paper id", unique=True, primary_key=True)