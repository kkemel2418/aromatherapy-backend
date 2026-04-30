from flask import Blueprint, request, jsonify
from models import db
from models.usage_history import UsageHistory
from models.user import User

usage_history_bp = Blueprint('usage_history', __name__, url_prefix='/api/usage-history')


@usage_history_bp.route('/', methods=['GET'])
def get_all():
    history = UsageHistory.query.all()
    return jsonify([item.to_dict() for item in history]), 200


@usage_history_bp.route('/user/<int:user_id>', methods=['GET'])
def get_by_user(user_id):
    user = db.session.get(User, user_id)
    if user is None:
        return jsonify({'error': 'Usuário não encontrado'}), 404
    history = UsageHistory.query.filter_by(user_id=user_id).all()
    return jsonify([item.to_dict() for item in history]), 200


@usage_history_bp.route('/<int:item_id>', methods=['GET'])
def get_one(item_id):
    item = db.session.get(UsageHistory, item_id)
    if item is None:
        return jsonify({'error': 'Registro não encontrado'}), 404
    return jsonify(item.to_dict()), 200


@usage_history_bp.route('/', methods=['POST'])
def create():
    data = request.get_json()
    if not data:
        return jsonify({'error': 'Nenhum dado enviado'}), 400

    required = ['user_id', 'item_name', 'oil_or_blend']
    for field in required:
        if not data.get(field):
            return jsonify({'error': f'O campo "{field}" é obrigatório'}), 400

    if data['oil_or_blend'] not in ['oil', 'blend']:
        return jsonify({'error': '"oil_or_blend" deve ser "oil" ou "blend"'}), 400

    user = db.session.get(User, data['user_id'])
    if user is None:
        return jsonify({'error': 'Usuário não encontrado'}), 404

    item = UsageHistory(
        user_id=data['user_id'],
        item_id=data.get('item_id'),
        item_name=data['item_name'],
        oil_or_blend=data['oil_or_blend'],
        notes=data.get('notes'),
    )
    db.session.add(item)
    db.session.commit()
    return jsonify(item.to_dict()), 201


@usage_history_bp.route('/<int:item_id>', methods=['PUT'])
def update(item_id):
    item = db.session.get(UsageHistory, item_id)
    if item is None:
        return jsonify({'error': 'Registro não encontrado'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'error': 'Nenhum dado enviado'}), 400

    if 'item_name' in data:
        item.item_name = data['item_name']
    if 'oil_or_blend' in data:
        if data['oil_or_blend'] not in ['oil', 'blend']:
            return jsonify({'error': '"oil_or_blend" deve ser "oil" ou "blend"'}), 400
        item.oil_or_blend = data['oil_or_blend']
    if 'notes' in data:
        item.notes = data['notes']

    db.session.commit()
    return jsonify(item.to_dict()), 200


@usage_history_bp.route('/<int:item_id>', methods=['DELETE'])
def delete(item_id):
    item = db.session.get(UsageHistory, item_id)
    if item is None:
        return jsonify({'error': 'Registro não encontrado'}), 404

    db.session.delete(item)
    db.session.commit()
    return jsonify({'message': 'Registro deletado com sucesso'}), 200
