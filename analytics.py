from flask import Blueprint, request, jsonify
from src.models.horse_racing import db, Horse, Race, RaceEntry, Prediction, BettingRecord
from datetime import datetime, date
import requests
import json
import numpy as np
from sqlalchemy import func, desc

analytics_bp = Blueprint('analytics', __name__, url_prefix='/api/analytics')

@analytics_bp.route('/horses', methods=['GET'])
def get_horses():
    """Get all horses with optional filtering"""
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    trainer = request.args.get('trainer')
    
    query = Horse.query
    
    if trainer:
        query = query.filter(Horse.trainer.ilike(f'%{trainer}%'))
    
    horses = query.paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    return jsonify({
        'success': True,
        'horses': [horse.to_dict() for horse in horses.items],
        'total': horses.total,
        'pages': horses.pages,
        'current_page': page
    })

@analytics_bp.route('/races/today', methods=['GET'])
def get_todays_races():
    """Get today's races"""
    today = date.today()
    races = Race.query.filter(Race.race_date == today).all()
    
    return jsonify({
        'success': True,
        'races': [race.to_dict() for race in races],
        'count': len(races)
    })

@analytics_bp.route('/predictions/top-picks', methods=['GET'])
def get_top_picks():
    """Get today's top picks based on composite selection index"""
    today = date.today()
    
    # Get today's races with entries and predictions
    top_picks = db.session.query(
        RaceEntry, Horse, Race, Prediction
    ).join(
        Horse, RaceEntry.horse_id == Horse.id
    ).join(
        Race, RaceEntry.race_id == Race.id
    ).outerjoin(
        Prediction, (Prediction.race_id == Race.id) & (Prediction.horse_id == Horse.id)
    ).filter(
        Race.race_date == today
    ).order_by(
        desc(RaceEntry.composite_selection_index)
    ).limit(10).all()
    
    picks = []
    for entry, horse, race, prediction in top_picks:
        pick = {
            'race': race.to_dict(),
            'horse': horse.to_dict(),
            'entry': entry.to_dict(),
            'prediction': prediction.to_dict() if prediction else None
        }
        picks.append(pick)
    
    return jsonify({
        'success': True,
        'top_picks': picks,
        'generated_at': datetime.utcnow().isoformat()
    })

@analytics_bp.route('/tabgold/scrape', methods=['POST'])
def scrape_tabgold_data():
    """Scrape data from Tabgold API (placeholder - user should provide actual code)"""
    data = request.get_json()
    race_date = data.get('race_date', date.today().isoformat())
    racecourse = data.get('racecourse', 'greyville')
    
    # Placeholder for Tabgold scraping
    # User should provide actual implementation to avoid API credit usage
    
    return jsonify({
        'success': False,
        'message': 'Tabgold scraping not implemented. Please provide user code to avoid API credit usage.',
        'requested_date': race_date,
        'requested_racecourse': racecourse
    })

@analytics_bp.route('/features/calculate', methods=['POST'])
def calculate_features():
    """Calculate advanced features for a horse entry"""
    data = request.get_json()
    entry_id = data.get('entry_id')
    
    if not entry_id:
        return jsonify({
            'success': False,
            'error': 'entry_id is required'
        }), 400
    
    entry = RaceEntry.query.get(entry_id)
    if not entry:
        return jsonify({
            'success': False,
            'error': 'Race entry not found'
        }), 404
    
    # Calculate features (simplified implementation)
    features = calculate_horse_features(entry)
    
    # Update the entry with calculated features
    entry.speed_index = features.get('speed_index', 0)
    entry.form_momentum = features.get('form_momentum', 0)
    entry.trainer_jockey_synergy = features.get('trainer_jockey_synergy', 0)
    entry.composite_selection_index = features.get('composite_selection_index', 0)
    
    db.session.commit()
    
    return jsonify({
        'success': True,
        'features': features,
        'entry': entry.to_dict()
    })

@analytics_bp.route('/betting/performance', methods=['GET'])
def get_betting_performance():
    """Get betting performance statistics"""
    days = request.args.get('days', 30, type=int)
    
    # Calculate date range
    end_date = datetime.utcnow()
    start_date = end_date.replace(day=end_date.day - days)
    
    # Get betting records
    records = BettingRecord.query.filter(
        BettingRecord.created_at >= start_date
    ).all()
    
    if not records:
        return jsonify({
            'success': True,
            'performance': {
                'total_bets': 0,
                'total_stake': 0,
                'total_payout': 0,
                'profit_loss': 0,
                'win_rate': 0,
                'roi': 0
            }
        })
    
    total_bets = len(records)
    total_stake = sum(record.stake for record in records)
    total_payout = sum(record.payout or 0 for record in records)
    profit_loss = sum(record.profit_loss or 0 for record in records)
    wins = len([r for r in records if r.result == 'win'])
    win_rate = (wins / total_bets) * 100 if total_bets > 0 else 0
    roi = (profit_loss / total_stake) * 100 if total_stake > 0 else 0
    
    return jsonify({
        'success': True,
        'performance': {
            'total_bets': total_bets,
            'total_stake': total_stake,
            'total_payout': total_payout,
            'profit_loss': profit_loss,
            'win_rate': round(win_rate, 2),
            'roi': round(roi, 2)
        },
        'period_days': days
    })

@analytics_bp.route('/weight-tuning/monte-carlo', methods=['POST'])
def monte_carlo_weight_tuning():
    """Perform Monte Carlo weight tuning for feature optimization"""
    data = request.get_json()
    iterations = data.get('iterations', 1000)
    
    # Simplified Monte Carlo simulation for weight tuning
    weights = {
        'breeding_score': np.random.uniform(0.1, 0.3, iterations),
        'speed_index': np.random.uniform(0.2, 0.4, iterations),
        'form_momentum': np.random.uniform(0.1, 0.3, iterations),
        'trainer_jockey_synergy': np.random.uniform(0.1, 0.2, iterations)
    }
    
    # Simulate performance for each weight combination
    best_performance = 0
    best_weights = {}
    
    for i in range(iterations):
        current_weights = {
            'breeding_score': weights['breeding_score'][i],
            'speed_index': weights['speed_index'][i],
            'form_momentum': weights['form_momentum'][i],
            'trainer_jockey_synergy': weights['trainer_jockey_synergy'][i]
        }
        
        # Normalize weights
        total_weight = sum(current_weights.values())
        normalized_weights = {k: v/total_weight for k, v in current_weights.items()}
        
        # Simulate performance (placeholder calculation)
        performance = simulate_performance(normalized_weights)
        
        if performance > best_performance:
            best_performance = performance
            best_weights = normalized_weights
    
    return jsonify({
        'success': True,
        'best_weights': best_weights,
        'best_performance': best_performance,
        'iterations': iterations,
        'method': 'Monte Carlo'
    })

def calculate_horse_features(entry):
    """Calculate advanced features for a horse entry"""
    # Simplified feature calculation
    # In production, this would use historical data and complex algorithms
    
    horse = entry.horse
    race = entry.race
    
    # Breeding Score (based on horse's breeding_score)
    breeding_score = horse.breeding_score or 0.5
    
    # Speed Index (simplified calculation)
    speed_index = np.random.uniform(0.3, 0.9)  # Placeholder
    
    # Form Momentum (based on recent performance)
    form_momentum = np.random.uniform(0.2, 0.8)  # Placeholder
    
    # Trainer-Jockey Synergy
    trainer_jockey_synergy = np.random.uniform(0.1, 0.7)  # Placeholder
    
    # Composite Selection Index
    weights = {
        'breeding_score': 0.25,
        'speed_index': 0.35,
        'form_momentum': 0.25,
        'trainer_jockey_synergy': 0.15
    }
    
    composite_selection_index = (
        breeding_score * weights['breeding_score'] +
        speed_index * weights['speed_index'] +
        form_momentum * weights['form_momentum'] +
        trainer_jockey_synergy * weights['trainer_jockey_synergy']
    )
    
    return {
        'breeding_score': breeding_score,
        'speed_index': speed_index,
        'form_momentum': form_momentum,
        'trainer_jockey_synergy': trainer_jockey_synergy,
        'composite_selection_index': composite_selection_index
    }

def simulate_performance(weights):
    """Simulate performance for given weights (placeholder)"""
    # This would typically use historical data to validate weight combinations
    return np.random.uniform(0.5, 0.95)  # Placeholder performance score

