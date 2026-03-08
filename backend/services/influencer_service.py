from models.influencer_model import Influencer

def create_influencer(db, data):

    influencer = Influencer(
        username=data["username"],
        name=data["name"],
        followers=data["followers"],
        following=data["following"],
        posts=data["posts"],
        engagement_rate=data["engagement_rate"],
        category=data["category"]
    )
    print("adding influencer to db:", influencer)

    db.add(influencer)
    print("committing to db")
    db.commit()
    db.refresh(influencer)

    return influencer


def get_influencers(db):

    return db.query(Influencer).all()