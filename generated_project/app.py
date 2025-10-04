from flask import Flask, request, jsonify
from models import User, TodoList, TodoItem
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# User authentication route
@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username'], password=data['password']).first()
    if user:
        return jsonify({'message': 'Login successful'}), 200
    else:
        return jsonify({'message': 'Invalid username or password'}), 401

# Todo list creation route
@app.route('/todo_lists', methods=['POST'])
def create_todo_list():
    data = request.get_json()
    todo_list = TodoList(title=data['title'], user_id=data['user_id'])
    db.session.add(todo_list)
    db.session.commit()
    return jsonify({'message': 'Todo list created successfully'}), 201

# Todo item addition route
@app.route('/todo_lists/<int:todo_list_id>/todo_items', methods=['POST'])
def add_todo_item(todo_list_id):
    data = request.get_json()
    todo_item = TodoItem(title=data['title'], todo_list_id=todo_list_id)
    db.session.add(todo_item)
    db.session.commit()
    return jsonify({'message': 'Todo item added successfully'}), 201

# Todo item deletion route
@app.route('/todo_lists/<int:todo_list_id>/todo_items/<int:todo_item_id>', methods=['DELETE'])
def delete_todo_item(todo_list_id, todo_item_id):
    todo_item = TodoItem.query.get(todo_item_id)
    if todo_item:
        db.session.delete(todo_item)
        db.session.commit()
        return jsonify({'message': 'Todo item deleted successfully'}), 200
    else:
        return jsonify({'message': 'Todo item not found'}), 404

# Todo item edit route
@app.route('/todo_lists/<int:todo_list_id>/todo_items/<int:todo_item_id>', methods=['PUT'])
def edit_todo_item(todo_list_id, todo_item_id):
    data = request.get_json()
    todo_item = TodoItem.query.get(todo_item_id)
    if todo_item:
        todo_item.title = data['title']
        db.session.commit()
        return jsonify({'message': 'Todo item updated successfully'}), 200
    else:
        return jsonify({'message': 'Todo item not found'}), 404

if __name__ == '__main__':
    app.run(debug=True)
