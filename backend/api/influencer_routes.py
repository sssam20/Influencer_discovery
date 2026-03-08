from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database.db import SessionLocal
from services.influencer_service import *

router = APIRouter()

class InfluencerCreate(BaseModel):
    username: str
    name: str
    followers: int
    following: int
    posts: int
    engagement_rate: float
    category: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/influencer")
def create(data: InfluencerCreate, db: Session = Depends(get_db)):
    return create_influencer(db, data.dict())

@router.get("/influencers")
def list_all(db: Session = Depends(get_db)):
    return get_influencers(db)