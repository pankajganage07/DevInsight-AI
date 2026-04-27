from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base


class Explanation(Base):
    __tablename__ = "explanations"
    id = Column(String, primary_key=True)
    file_id = Column(String, ForeignKey("files.id"))
    explanation = Column(String)
    created_at = Column(DateTime)

    file = relationship("File", back_populates="explanations")
