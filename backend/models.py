from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime


class Card(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    text: str
    pinyin: Optional[str] = None
    meaning: Optional[str] = None
    card_type: str  # 'character' | 'word' | 'sentence'
    next_review: datetime = Field(default_factory=datetime.utcnow)
    interval: int = 1  # days until next review
    easiness: float = 2.5
