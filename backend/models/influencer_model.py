from sqlalchemy import Column, Integer, String, Float
from database.db import Base, engine

class Influencer(Base):

    __tablename__ = "influencers"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String)
    name = Column(String)
    followers = Column(Integer)
    following = Column(Integer)
    posts = Column(Integer)
    engagement_rate = Column(Float)
    category = Column(String)

Base.metadata.create_all(bind=engine)