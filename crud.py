from sqlalchemy.orm import Session
from models import Favorites


def save_favorites(session: Session, user_email: str, query: str, preview: str):
    favorite = Favorites(user_email=user_email, query=query, preview=preview)
    session.add(favorite)
    session.commit()
    session.refresh(favorite)
    return favorite

def get_favorites(session: Session, user_email: str):
    return session.query(Favorites).filter(Favorites.user_email == user_email).all()

