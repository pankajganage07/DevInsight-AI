# CREATE TABLE explanations (
#     id TEXT PRIMARY KEY,
#     file_id TEXT,
#     code_hash TEXT,
#     explanation TEXT,
#     created_at DATETIME,
#     FOREIGN KEY (file_id) REFERENCES files(id)
# );
from sqlalchemy import Column, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from app.db.base import Base


class Explanation(Base):
    __tablename__ = "explanations"
    id = Column(String, primary_key=True)
    file_id = Column(String, ForeignKey("files.id"))
    code_hash = Column(String)
    explanation = Column(String)
    created_at = Column(DateTime)

    file = relationship("File", back_populates="explanations")
