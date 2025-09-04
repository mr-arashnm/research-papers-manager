from pydantic import BaseModel, constr, field_validator
from typing import List, Optional
from datetime import datetime
from app.config import db
from bson import ObjectId

class PaperCreate(BaseModel):
    title: constr(min_length=1, max_length=200) # type: ignore
    authors: List[constr(min_length=1, max_length=100)] # type: ignore
    abstract: constr(min_length=1, max_length=1000) # type: ignore
    publication_date: str  # ISO format string
    journal_conference: constr(min_length=1, max_length=200) # type: ignore
    keywords: List[constr(min_length=1, max_length=50)] # type: ignore
    citations: List[str] = []
    
    @field_validator('authors')
    def validate_authors(cls, v):
        if len(v) < 1 or len(v) > 5:
            raise ValueError("Authors must be between 1 and 5 items")
        return v
    
    @field_validator('keywords')
    def validate_keywords(cls, v):
        if len(v) < 1 or len(v) > 5:
            raise ValueError("Keywords must be between 1 and 5 items")
        return v
    
    @field_validator('citations')
    def validate_citations(cls, v):
        if len(v) > 5:
            raise ValueError("Citations must be between 0 and 5 items")
        
        # بررسی وجود شناسه‌های استناد
        for citation_id in v:
            try:
                if not db.papers.find_one({"_id": ObjectId(citation_id)}):
                    raise ValueError(f"Citation ID {citation_id} not found")
            except:
                raise ValueError(f"Invalid citation ID format: {citation_id}")
        return v
    
    @field_validator('publication_date')
    def validate_publication_date(cls, v):
        try:
            datetime.fromisoformat(v)
            return v
        except ValueError:
            raise ValueError("Invalid date format. Use ISO format (YYYY-MM-DD)")

class PaperResponse(BaseModel):
    id: str
    title: str
    authors: List[str]
    abstract: str
    publication_date: str  # ISO format string
    journal_conference: str
    keywords: List[str]
    citation_count: int
    views: int