from fastapi import APIRouter , status , HTTPException , Depends 
from sqlalchemy.orm import Session
from db.db import get_db 
from typing import List , Optional
from models.notes_models import Note , User
from schemas.notes_schema import NoteResponse , CreateNote , NoteUpdate
from core.security import get_current_user

router = APIRouter()

@router.get("/")
def root():
    return {"message": "This is Root"}

@router.post("/notes" , response_model=NoteResponse , status_code=status.HTTP_201_CREATED)
def create_note(note: CreateNote ,  current_user: User = Depends(get_current_user) , db : Session = Depends(get_db)):
    db.query(Note).filter(User.id == current_user.id).first()
    new_note = Note(title=note.title , content=note.content)
    
    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note

@router.get("/notes" , response_model=List[NoteResponse])
def get_notes(q: Optional[str] = None,
            sort: str = "desc",
            limit: int = 10, 
            skip: int = 0, 
            db: Session = Depends(get_db)):

    query =  db.query(Note) 
    
    if q:
        query = query.filter(Note.title.contains(q) | Note.content.contains(q))
    
    if sort == "asc":
        query = query.order_by(Note.created_at.asc())
    elif sort == "desc":
        query = query.order_by(Note.created_at.desc())
    else:
        raise HTTPException(
            status_code=400,
            detail="Invalid sort order. Use 'asc' or 'desc'."
            )

    query = query.offset(skip).limit(limit)

    notes = query.all()
    return notes


@router.get("/notes/{note_id}")
def get_note_by_id( note_id: int ,  db: Session = Depends(get_db)):
    note =  db.query(Note).filter(Note.id == note_id).first() 
        
    if note is None:
        raise HTTPException(
            status_code=404, 
            detail="note not found..")
            
    return note

@router.put("/notes/{note_id}" , response_model=NoteResponse)
def update_note(note: NoteUpdate , note_id: int , db: Session = Depends(get_db)):
    existing_note = db.query(Note).filter(Note.id == note_id).first()
    
    if existing_note is None:
        raise HTTPException(
            status_code=404, 
            detail="note not found..")
    
    existing_note.title = note.title
    existing_note.content = note.content
    db.commit()
    db.refresh(existing_note)
    
    return existing_note

@router.delete("/notes/{note_id}")
def delete_note(note_id: int , db: Session = Depends(get_db)):
    existing_note = db.query(Note).filter(Note.id == note_id).first()
    
    if existing_note is None:
        raise HTTPException(
            status_code=404, 
            detail="note not found..")
    
    db.delete(existing_note)
    db.commit()
    
