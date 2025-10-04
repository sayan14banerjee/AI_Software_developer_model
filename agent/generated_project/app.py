from flask import Flask, render_template, request, redirect, url_for
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from models import User, TodoList, TodoItem

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret_key'

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('todo'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/todo', methods=['GET', 'POST'])
@login_required
def todo():
    if request.method == 'POST':
        title = request.form['title']
        todo_list = TodoList(title=title, user=current_user)
        todo_list.save_to_db()
        return redirect(url_for('todo'))
    todo_lists = TodoList.query.filter_by(user=current_user).all()
    return render_template('todo.html', todo_lists=todo_lists)

@app.route('/todo/<id>', methods=['GET', 'POST'])
@login_required
def todo_item(id):
    todo_list = TodoList.query.get(id)
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        todo_item = TodoItem(title=title, description=description, todo_list=todo_list)
        todo_item.save_to_db()
        return redirect(url_for('todo_item', id=id))
    todo_items = TodoItem.query.filter_by(todo_list=todo_list).all()
    return render_template('todo_item.html', todo_items=todo_items)

@app.route('/todo/<id>/delete', methods=['POST'])
@login_required
def delete_todo_list(id):
    todo_list = TodoList.query.get(id)
    if todo_list:
        todo_list.delete_from_db()
    return redirect(url_for('todo'))

@app.route('/todo/<id>/item/<item_id>/delete', methods=['POST'])
@login_required
def delete_todo_item(id, item_id):
    todo_item = TodoItem.query.get(item_id)
    if todo_item:
        todo_item.delete_from_db()
    return redirect(url_for('todo_item', id=id))

@app.route('/todo/<id>/item/<item_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_todo_item(id, item_id):
    todo_item = TodoItem.query.get(item_id)
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        todo_item.title = title
        todo_item.description = description
        todo_item.save_to_db()
        return redirect(url_for('todo_item', id=id))
    return render_template('edit_todo_item.html', todo_item=todo_item)

if __name__ == '__main__':
    app.run(debug=True)