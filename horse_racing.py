from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json

db = SQLAlchemy()

class Horse(db.Model):
    __tablename__ = 'horses'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    sex = db.Column(db.String(10))
    rating = db.Column(db.Integer)
    trainer = db.Column(db.String(100))
    jockey = db.Column(db.String(100))
    breeding_score = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    race_entries = db.relationship('RaceEntry', backref='horse', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'age': self.age,
            'sex': self.sex,
            'rating': self.rating,
            'trainer': self.trainer,
            'jockey': self.jockey,
            'breeding_score': self.breeding_score,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }

class Race(db.Model):
    __tablename__ = 'races'
    
    id = db.Column(db.Integer, primary_key=True)
    race_name = db.Column(db.String(200), nullable=False)
    race_date = db.Column(db.Date, nullable=False)
    race_time = db.Column(db.Time)
    racecourse = db.Column(db.String(100), nullable=False)
    distance = db.Column(db.Integer)  # in meters
    going = db.Column(db.String(50))  # track condition
    race_type = db.Column(db.String(50))
    prize_money = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    race_entries = db.relationship('RaceEntry', backref='race', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'race_name': self.race_name,
            'race_date': self.race_date.isoformat() if self.race_date else None,
            'race_time': self.race_time.isoformat() if self.race_time else None,
            'racecourse': self.racecourse,
            'distance': self.distance,
            'going': self.going,
            'race_type': self.race_type,
            'prize_money': self.prize_money,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class RaceEntry(db.Model):
    __tablename__ = 'race_entries'
    
    id = db.Column(db.Integer, primary_key=True)
    horse_id = db.Column(db.Integer, db.ForeignKey('horses.id'), nullable=False)
    race_id = db.Column(db.Integer, db.ForeignKey('races.id'), nullable=False)
    barrier_number = db.Column(db.Integer)
    weight = db.Column(db.Float)  # in kg
    odds = db.Column(db.Float)
    finishing_position = db.Column(db.Integer)
    margin = db.Column(db.String(20))
    sectionals = db.Column(db.Text)  # JSON string of sectional times
    speed_index = db.Column(db.Float)
    form_momentum = db.Column(db.Float)
    trainer_jockey_synergy = db.Column(db.Float)
    composite_selection_index = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def get_sectionals(self):
        """Parse sectionals from JSON string"""
        if self.sectionals:
            try:
                return json.loads(self.sectionals)
            except json.JSONDecodeError:
                return []
        return []
    
    def set_sectionals(self, sectionals_list):
        """Store sectionals as JSON string"""
        self.sectionals = json.dumps(sectionals_list)
    
    def to_dict(self):
        return {
            'id': self.id,
            'horse_id': self.horse_id,
            'race_id': self.race_id,
            'barrier_number': self.barrier_number,
            'weight': self.weight,
            'odds': self.odds,
            'finishing_position': self.finishing_position,
            'margin': self.margin,
            'sectionals': self.get_sectionals(),
            'speed_index': self.speed_index,
            'form_momentum': self.form_momentum,
            'trainer_jockey_synergy': self.trainer_jockey_synergy,
            'composite_selection_index': self.composite_selection_index,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Prediction(db.Model):
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    race_id = db.Column(db.Integer, db.ForeignKey('races.id'), nullable=False)
    horse_id = db.Column(db.Integer, db.ForeignKey('horses.id'), nullable=False)
    predicted_position = db.Column(db.Integer)
    confidence_score = db.Column(db.Float)
    prediction_model = db.Column(db.String(100))
    features_used = db.Column(db.Text)  # JSON string of features
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    race = db.relationship('Race', backref='predictions')
    horse = db.relationship('Horse', backref='predictions')
    
    def get_features_used(self):
        """Parse features from JSON string"""
        if self.features_used:
            try:
                return json.loads(self.features_used)
            except json.JSONDecodeError:
                return {}
        return {}
    
    def set_features_used(self, features_dict):
        """Store features as JSON string"""
        self.features_used = json.dumps(features_dict)
    
    def to_dict(self):
        return {
            'id': self.id,
            'race_id': self.race_id,
            'horse_id': self.horse_id,
            'predicted_position': self.predicted_position,
            'confidence_score': self.confidence_score,
            'prediction_model': self.prediction_model,
            'features_used': self.get_features_used(),
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class BettingRecord(db.Model):
    __tablename__ = 'betting_records'
    
    id = db.Column(db.Integer, primary_key=True)
    race_id = db.Column(db.Integer, db.ForeignKey('races.id'), nullable=False)
    horse_id = db.Column(db.Integer, db.ForeignKey('horses.id'), nullable=False)
    bet_type = db.Column(db.String(50))  # win, place, each-way, etc.
    stake = db.Column(db.Float)
    odds = db.Column(db.Float)
    bookmaker = db.Column(db.String(100))
    result = db.Column(db.String(20))  # win, lose, void
    payout = db.Column(db.Float)
    profit_loss = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    race = db.relationship('Race', backref='betting_records')
    horse = db.relationship('Horse', backref='betting_records')
    
    def to_dict(self):
        return {
            'id': self.id,
            'race_id': self.race_id,
            'horse_id': self.horse_id,
            'bet_type': self.bet_type,
            'stake': self.stake,
            'odds': self.odds,
            'bookmaker': self.bookmaker,
            'result': self.result,
            'payout': self.payout,
            'profit_loss': self.profit_loss,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

