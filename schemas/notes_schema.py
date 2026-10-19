from pydantic import BaseModel , Field
from datetime import datetime
from pydantic import ConfigDict

class CreateNote(BaseModel):
    title : str = Field(min_length=3 , max_length=30)
    content : str = Field(min_length=10 , max_length=50)
    
class NoteResponse(BaseModel):
    id: int = Field(gt=0)
    title : str = Field(min_length=3 , max_length=30)
    content : str = Field(min_length=10 , max_length=50)
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

class NoteUpdate(BaseModel):
    title: str = Field(min_length=3 , max_length=10)
    content : str = Field(min_length=10 , max_length=50)
    created_at: datetime
    updated_at: datetime
