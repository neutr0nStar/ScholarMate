from pydantic import BaseModel, Field

class TokenData(BaseModel):
    id: str = Field(description="User ID")