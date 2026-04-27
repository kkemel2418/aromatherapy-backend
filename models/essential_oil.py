from models import db
from datetime import datetime

class EssentialOil(db.Model):
    __tablename__ = 'essential_oils'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text)
    benefits = db.Column(db.Text)
    usage_instructions = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'benefits': self.benefits,
            'usage_instructions': self.usage_instructions,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }