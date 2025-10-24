from pydantic import BaseModel
from datetime import datetime

class BookBase(BaseModel):
    title: str
    author: str
    isbn: str
    copies: int = 1

class BookCreate(BookBase): pass

class Book(BookBase):
    id: int
    class Config: orm_mode = True

class MemberBase(BaseModel):
    name: str
    email: str

class MemberCreate(MemberBase): pass

class Member(MemberBase):
    id: int
    class Config: orm_mode = True

class LoanBase(BaseModel):
    book_id: int
    member_id: int
    due_date: datetime

class LoanCreate(LoanBase): pass

class Loan(LoanBase):
    id: int
    loan_date: datetime
    returned: bool
    class Config: orm_mode = True
