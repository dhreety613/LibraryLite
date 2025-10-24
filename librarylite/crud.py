from sqlalchemy.orm import Session
from datetime import datetime
from . import models, schemas

class LibraryService:
    """Encapsulated CRUD service using OOP principles"""

    def __init__(self, db: Session):
        self.db = db

    # BOOKS
    def add_book(self, data: schemas.BookCreate):
        book = models.Book(**data.dict())
        self.db.add(book)
        self.db.commit()
        self.db.refresh(book)
        return book

    def get_books(self):
        return self.db.query(models.Book).all()

    # MEMBERS
    def add_member(self, data: schemas.MemberCreate):
        member = models.Member(**data.dict())
        self.db.add(member)
        self.db.commit()
        self.db.refresh(member)
        return member

    def get_members(self):
        return self.db.query(models.Member).all()

    # LOANS
    def issue_loan(self, data: schemas.LoanCreate):
        book = self.db.query(models.Book).filter(models.Book.id == data.book_id).first()
        if not book or book.copies <= 0:
            raise ValueError("Book unavailable")
        book.copies -= 1
        loan = models.Loan(**data.dict(), loan_date=datetime.utcnow(), returned=False)
        self.db.add(loan)
        self.db.commit()
        self.db.refresh(loan)
        return loan

    def return_loan(self, loan_id: int):
        loan = self.db.query(models.Loan).filter(models.Loan.id == loan_id).first()
        if not loan or loan.returned:
            raise ValueError("Invalid loan")
        loan.returned = True
        book = self.db.query(models.Book).filter(models.Book.id == loan.book_id).first()
        if book:
            book.copies += 1
        self.db.commit()
        self.db.refresh(loan)
        return loan
