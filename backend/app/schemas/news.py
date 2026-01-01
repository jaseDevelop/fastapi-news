from pydantic import BaseModel, Field

class NewsBase(BaseModel):
    name: str = Field(
        ...,
        min_length = 4,
        max_length = 20,
        description = "Name of the news article",
    )
    description: str = Field(
        ...,
        min_length = 25,
        max_length = 300,
        description = "Description of the news article",
    )

class NewsCreate(NewsBase):
    pass

class NewsResponse(NewsBase):
    id: int = Field(..., description = "ID of the news article")

    class Config:
        from_attributes = True

class NewsListResponse(BaseModel):
    news: list[NewsResponse]