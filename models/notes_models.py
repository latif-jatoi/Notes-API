from db.db import Base
from sqlalchemy import Column , String , Integer , DateTime
from datetime import datetime
from sqlalchemy import ForeignKey

class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer , primary_key=True , index=True)
    title = Column(String , nullable=False)
    content = Column(String , nullable=False)
    created_at = Column(DateTime , default=datetime.utcnow)
    updated_at = Column(DateTime , default=datetime.utcnow , onupdate=datetime.utcnow)
    user_id = Column(Integer , ForeignKey("users.id") , nullable=False)
    user = relationship("User", back_populates="notes")
