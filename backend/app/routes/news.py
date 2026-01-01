from fastapi import APIRouter, Depends, HTTPException, status

from sqlalchemy.orm import Session
from typing import List

from ..database import get_db
from ..services.news_service import NewsService
from ..schemas import NewsResponse, NewsListResponse, NewsCreate

router = APIRouter(
    prefix = "/api/news",
    tags = ["news"],
)

@router.get("", response_model = NewsListResponse, status_code = status.HTTP_200_OK)
def get_all_news(session: Session = Depends(get_db)):
    service = NewsService(session = session)
    return service.get_all_news()

@router.get("/{news_id}", response_model = NewsResponse, status_code = status.HTTP_200_OK)
def get_news(news_id: int, session: Session = Depends(get_db)):
    service = NewsService(session = session)
    return service.get_new_by_id(news_id = news_id)