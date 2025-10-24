from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class BaseModel(Base):
    __abstract__ = True
    id = Column(Integer, primary_key=True, index=True)

class Book(BaseModel):
    __tablename__ = "books"
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    isbn = Column(String, unique=True, nullable=False)
    copies = Column(Integer, default=1)
    loans = relationship("Loan", back_populates="book")

class Member(BaseModel):
    __tablename__ = "members"
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    loans = relationship("Loan", back_populates="member")

class Loan(BaseModel):
    __tablename__ = "loans"
    book_id = Column(Integer, ForeignKey("books.id"))
    member_id = Column(Integer, ForeignKey("members.id"))
    loan_date = Column(DateTime, default=datetime.utcnow)
    due_date = Column(DateTime)
    returned = Column(Boolean, default=False)

    book = relationship("Book", back_populates="loans")
    member = relationship("Member", back_populates="loans")
