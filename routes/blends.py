from flask import Blueprint, request, jsonify
from models import db
from models.blend import Blend

blends_bp = Blueprint('blends', __name__, url_prefix='/api/blends')


@blends_bp.route('/', methods=['GET'])
def get_all():
    blends = Blend.query.all()
    return jsonify([blend.to_dict() for blend in blends]), 200


@blends_bp.route('/<int:blend_id>', methods=['GET'])
def get_one(blend_id):
    blend = db.session.get(Blend, blend_id)
    if blend is None:
        return jsonify({'error': 'Blend não encontrado'}), 404
    return jsonify(blend.to_dict()), 200


@blends_bp.route('/', methods=['POST'])
def create():
    data = request.get_json()
    if not data or not data.get('name'):
        return jsonify({'error': 'O campo "name" é obrigatório'}), 400

    blend = Blend(
        name=data['name'],
        description=data.get('description'),
        composition=data.get('composition'),
    )
    db.session.add(blend)
    db.session.commit()
    return jsonify(blend.to_dict()), 201


@blends_bp.route('/<int:blend_id>', methods=['PUT'])
def update(blend_id):
    blend = db.session.get(Blend, blend_id)
    if blend is None:
        return jsonify({'error': 'Blend não encontrado'}), 404

    data = request.get_json()
    if not data:
        return jsonify({'error': 'Nenhum dado enviado'}), 400

    if 'name' in data:
        blend.name = data['name']
    if 'description' in data:
        blend.description = data['description']
    if 'composition' in data:
        blend.composition = data['composition']

    db.session.commit()
    return jsonify(blend.to_dict()), 200


@blends_bp.route('/<int:blend_id>', methods=['DELETE'])
def delete(blend_id):
    blend = db.session.get(Blend, blend_id)
    if blend is None:
        return jsonify({'error': 'Blend não encontrado'}), 404

    db.session.delete(blend)
    db.session.commit()
    return jsonify({'message': 'Blend deletado com sucesso'}), 200
