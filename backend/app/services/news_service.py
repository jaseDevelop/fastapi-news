from sqlalchemy.orm import Session
from typing import Optional, List

from ..models import News
from ..reposetories.news_repository import NewsRepository
from ..schemas import NewsCreate, NewsResponse, NewsListResponse

from  fastapi import HTTPException, status

class NewsService:
    def __init__(self, session: Session):
        self.repository = NewsRepository(session = session)

    def get_all_news(self) -> NewsListResponse:
        news = self.repository.get_all()
        news_response = [NewsResponse.model_validate(n) for n in news]
        return NewsListResponse(news = news_response)

    def get_new_by_id(self, news_id: int) -> NewsResponse:
        news = self.repository.get_by_id(news_id = news_id)
        if not news:
            raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "The requested news was not found."
            )
        return NewsResponse.model_validate(news)

    def create_news(self, news_data: NewsCreate) -> NewsResponse:
        news = self.repository.create(news_data = news_data)
        return NewsResponse.model_validate(news)



