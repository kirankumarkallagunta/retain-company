from flask import Blueprint, request, jsonify
from .models import User, db
from .schemas import UserSchema
from werkzeug.security import generate_password_hash, check_password_hash

bp = Blueprint('users', __name__)
user_schema = UserSchema()
users_schema = UserSchema(many=True)

@bp.route('/users', methods=['GET'])
def get_users():
    return jsonify(users_schema.dump(User.query.all()))

@bp.route('/user/<int:id>', methods=['GET'])
def get_user(id):
    user = User.query.get_or_404(id)
    return user_schema.dump(user)

@bp.route('/users', methods=['POST'])
def create_user():
    data = request.json
    errors = user_schema.validate(data)
    if errors:
        return {'errors': errors}, 400

    hashed = generate_password_hash(data['password'])
    user = User(name=data['name'], email=data['email'], password=hashed)
    db.session.add(user)
    db.session.commit()
    return user_schema.dump(user), 201

@bp.route('/user/<int:id>', methods=['PUT'])
def update_user(id):
    user = User.query.get_or_404(id)
    data = request.json
    if 'name' in data:
        user.name = data['name']
    if 'email' in data:
        user.email = data['email']
    if 'password' in data:
        user.password = generate_password_hash(data['password'])
    db.session.commit()
    return user_schema.dump(user)

@bp.route('/user/<int:id>', methods=['DELETE'])
def delete_user(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return '', 204
