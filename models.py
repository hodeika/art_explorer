from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from database import Base

class Favorites(Base):
    __tablename__ = 'favorites'

    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String(150), nullable=False)
    query = Column(String(150), nullable=False)
    preview = Column(String(500), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<Favorites(user={self.user_email}, query={self.query})>"