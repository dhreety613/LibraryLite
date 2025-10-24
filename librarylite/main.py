from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from .database import Base, engine, get_db
from . import schemas, crud, models

Base.metadata.create_all(bind=engine)
app = FastAPI(title="LibraryLite")

# Frontend setup
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/")
def home(request: Request, db: Session = Depends(get_db)):
    service = crud.LibraryService(db)
    books = service.get_books()
    members = service.get_members()
    return templates.TemplateResponse("index.html", {"request": request, "books": books, "members": members})

# API routes
@app.post("/books/", response_model=schemas.Book)
def add_book(data: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.LibraryService(db).add_book(data)

@app.post("/members/", response_model=schemas.Member)
def add_member(data: schemas.MemberCreate, db: Session = Depends(get_db)):
    return crud.LibraryService(db).add_member(data)

@app.post("/loans/", response_model=schemas.Loan)
def issue_loan(data: schemas.LoanCreate, db: Session = Depends(get_db)):
    try:
        return crud.LibraryService(db).issue_loan(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/loans/{loan_id}/return", response_model=schemas.Loan)
def return_loan(loan_id: int, db: Session = Depends(get_db)):
    try:
        return crud.LibraryService(db).return_loan(loan_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
