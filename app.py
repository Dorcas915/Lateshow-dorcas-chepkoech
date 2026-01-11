from flask import Flask, request, jsonify
from models import db, Episode, Guest, Appearance
import os

app = Flask(__name__)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "instance", "lateshow.db")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{DB_PATH}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.get("/")
def home():
    return {"message": "Late Show API is running"}
    
@app.route("/episodes")
def get_episodes():
    episodes = Episode.query.all()
    return jsonify([e.to_dict() for e in episodes]), 200

@app.post("/episodes")
def create_episode():
    data = request.get_json()
    episode = Episode(date=data["date"], number=data["number"])
    db.session.add(episode)
    db.session.commit()
    return jsonify(episode.to_dict()), 201

@app.get("/guests")
def get_guests():
    guests = Guest.query.all()
    return jsonify([g.to_dict() for g in guests]), 200

@app.post("/guests")
def create_guest():
    data = request.get_json()
    guest = Guest(name=data["name"], occupation=data["occupation"])
    db.session.add(guest)
    db.session.commit()
    return jsonify(guest.to_dict()), 201

@app.route("/appearances")
def get_appearances():
    appearances = Appearance.query.all()
    return jsonify([{
        "id": a.id,
        "rating": a.rating,
        "episode_id": a.episode_id,
        "guest_id": a.guest_id
    } for a in appearances]), 200

@app.get("/episodes/<int:id>")
def get_episode_by_id(id):
    episode = Episode.query.get(id)
    if not episode:
        return {"error": "Episode not found"}, 404

    return jsonify({
            "id": episode.id,
            "date": episode.date,
            "number": episode.number,
            "appearances": [
                {
                    "id": a.id,
                    "rating": a.rating,
                    "guest_id": a.guest_id,
                    "episode_id": a.episode_id,
                    "guest": a.guest.to_dict()

                } for a in episode.appearances
            ]
        }), 200

@app.post("/appearances")
def create_appearance():
    data = request.get_json()

    try:
        appearance = Appearance(
            rating=data["rating"],
            guest_id=data["guest_id"],
            episode_id=data["episode_id"]
        )

        db.session.add(appearance)
        db.session.commit()
    except Exception as e:
        return {"error": str(e)}, 400

    return jsonify({
        "id": appearance.id,
        "rating": appearance.rating,
        "guest_id": appearance.guest_id,
        "episode_id": appearance.episode_id,
        "episode": appearance.episode.to_dict(),
        "guest": appearance.guest.to_dict()
    }), 201
    
if __name__ == "__main__":
    app.run(debug=True)
