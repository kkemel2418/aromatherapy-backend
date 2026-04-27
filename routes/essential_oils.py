from flask import Blueprint, request, jsonify
from models import db
from models.essential_oil import EssentialOil

essential_oils_bp = Blueprint('essential_oils', __name__, url_prefix='/api/essential-oils')


@essential_oils_bp.route('/', methods=['GET'])
def get_all():
    oils = EssentialOil.query.all()
    return jsonify([oil.to_dict() for oil in oils]), 200


@essential_oils_bp.route('/<int:oil_id>', methods=['GET'])
def get_one(oil_id):
    oil = db.session.get(EssentialOil, oil_id)
    if oil is None:
        return jsonify({'error': 'Óleo essencial não encontrado'}), 404
    return jsonify(oil.to_dict()), 200


@essential_oils_bp.route('/', methods=['POST'])
def create():
    data = request.get_json()
    if not data or not data.get('name'):
        return jsonify({'error': 'O campo "name" é obrigatório'}), 400

    oil = EssentialOil(
        name=data['name'],
        description=data.get('description'),
        benefits=data.get('benefits'),
        usage_instructions=data.get('usage_instructions'),
    )
    db.session.add(oil)
    db.session.commit()
    return jsonify(oil.to_dict()), 201


@essential_oils_bp.route('/<int:oil_id>', methods=['PUT'])
def update(oil_id):
    oil = db.session.get(EssentialOil, oil_id)
    if oil is None:
        return jsonify({'error': 'Óleo essencial não encontrado'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'error': 'Nenhum dado enviado'}), 400

    if 'name' in data:
        oil.name = data['name']
    if 'description' in data:
        oil.description = data['description']
    if 'benefits' in data:
        oil.benefits = data['benefits']
    if 'usage_instructions' in data:
        oil.usage_instructions = data['usage_instructions']

    db.session.commit()
    return jsonify(oil.to_dict()), 200


@essential_oils_bp.route('/<int:oil_id>', methods=['DELETE'])
def delete(oil_id):
    oil = db.session.get(EssentialOil, oil_id)
    if oil is None:
        return jsonify({'error': 'Óleo essencial não encontrado'}), 404

    db.session.delete(oil)
    db.session.commit()
    return jsonify({'message': 'Óleo essencial deletado com sucesso'}), 200
