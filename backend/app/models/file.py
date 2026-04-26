from sqlalchemy import Column, String, DateTime
from sqlalchemy.orm import relationship

from app.db.base import Base


class File(Base):
    __tablename__ = "files"
    id = Column(String, primary_key=True)
    name = Column(String)
    content = Column(String)
    language = Column(String)
    created_at = Column(DateTime)
    updated_at = Column(DateTime)

    explanations = relationship("Explanation", back_populates="file")
