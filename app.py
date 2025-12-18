from flask import Flask, jsonify, request # Web framework + JSON + request data
from flask_sqlalchemy import SQLAlchemy # ORM (like ActiveRecord)
from flask_cors import CORS             # CORS (like rack-cors)
from datetime import datetime

app = Flask(__name__)
CORS(app, origins=["http://localhost:5173"])

#Database configuration (SQLite, like Rails development)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:///photos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

#Model (like app/models/photo.rb)
class Photo(db.Model):
  id = db.Column(db.Integer, primary_key=True)
  name = db.Column(db.String(100), nullable=False)
  url = db.Column(db.String(500), nullable=False)
  width = db.Column(db.Integer)
  height= db.Column(db.Integer)
  created_at = db.Column(db.DateTime, default=datetime.utcnow)
  updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

  def to_dict(self):
    return{
      'id': self.id,
      'name': self.name,
      'url': self.url,
      'width': self.width,
      'height': self.height,
      'created_at': self.created_at.isoformat if self.created_at else None,
      'updated_at': self.updated_at.isoformat() if self.updated_at else None
    }
  
# Create database tables (like rails db:create + rails db:migrate combined)
with app.app_context():
  db.create_all()

def seed_data():
  if Photo.query.count() == 0:
    photos = [
            Photo(name="Mountain Lake", url="https://via.placeholder.com/400x300", width=400, height=300),
            Photo(name="City Skyline", url="https://via.placeholder.com/400x300", width=400, height=300)
        ]
    db.session.add_all(photos)
    db.session.commit()
    print("Sample photos created!")

with app.app_context():
  db.create_all()
  seed_data()


if __name__ == '__main__':
  app.run(debug=True, port=5000)