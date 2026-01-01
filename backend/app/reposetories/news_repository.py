from sqlalchemy.orm import Session
from typing import Optional, List

from ..models import News
from ..schemas import NewsCreate, NewsResponse, NewsListResponse

class NewsRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_all(self) -> List[News]:
        return self.session.query(News).all()

    def get_by_id(self, news_id: int) -> Optional[News]:
        return self.session.query(News).filter(News.id == news_id).first()

    def create(self, news_data: NewsCreate) -> News:
        db_news = News(**news_data.model_dump())
        self.session.add(db_news)
        self.session.commit()
        self.session.refresh(db_news)

        return db_news