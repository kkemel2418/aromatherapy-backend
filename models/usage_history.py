from models import db
from datetime import datetime

class UsageHistory(db.Model):
    __tablename__ = 'usage_history'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    item_id = db.Column(db.Integer)  # ID do óleo ou blend
    item_name = db.Column(db.String(120))
    oil_or_blend = db.Column(db.String(20))  # 'oil' ou 'blend'
    notes = db.Column(db.Text)
    used_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'item_name': self.item_name,
            'oil_or_blend': self.oil_or_blend,
            'notes': self.notes,
            'used_at': self.used_at.isoformat() if self.used_at else None
        }