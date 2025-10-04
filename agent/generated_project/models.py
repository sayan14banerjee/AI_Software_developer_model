from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String)
    password = Column(String)
    todo_lists = relationship('TodoList', backref='user')

    def __repr__(self):
        return f"User(id={self.id}, username='{self.username}', password='{self.password}')"

    def create_user(username, password):
        new_user = User(username=username, password=password)
        return new_user

class TodoList(Base):
    __tablename__ = 'todo_lists'
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    name = Column(String)
    todos = relationship('Todo', backref='todo_list')

    def __repr__(self):
        return f"TodoList(id={self.id}, user_id={self.user_id}, name='{self.name}')"

    def create_todo_list(user_id, name):
        new_todo_list = TodoList(user_id=user_id, name=name)
        return new_todo_list
