// Get the todo list element
const todoList = document.getElementById('todo-list');
// Get the add todo form
const addTodoForm = document.getElementById('add-todo-form');
// Get the edit todo form
const editTodoForm = document.getElementById('edit-todo-form');
// Get the delete todo button
const deleteTodoButton = document.getElementById('delete-todo-button');

// Add event listener to the add todo form
addTodoForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const todoItem = document.getElementById('todo-item').value;
    // Send request to the server to add the todo item
    fetch('/add-todo', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ todoItem: todoItem })
    })
    .then((response) => response.json())
    .then((data) => {
        // Update the todo list
        const todoListItem = document.createElement('li');
        todoListItem.textContent = todoItem;
        todoList.appendChild(todoListItem);
    });
});

// Add event listener to the edit todo form
editTodoForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const todoItem = document.getElementById('todo-item').value;
    const todoId = document.getElementById('todo-id').value;
    // Send request to the server to edit the todo item
    fetch('/edit-todo', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ todoItem: todoItem, todoId: todoId })
    })
    .then((response) => response.json())
    .then((data) => {
        // Update the todo list
        const todoListItems = todoList.children;
        for (let i = 0; i < todoListItems.length; i++) {
            if (todoListItems[i].id === todoId) {
                todoListItems[i].textContent = todoItem;
            }
        }
    });
});

// Add event listener to the delete todo button
deleteTodoButton.addEventListener('click', (e) => {
    e.preventDefault();
    const todoId = document.getElementById('todo-id').value;
    // Send request to the server to delete the todo item
    fetch('/delete-todo', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ todoId: todoId })
    })
    .then((response) => response.json())
    .then((data) => {
        // Update the todo list
        const todoListItems = todoList.children;
        for (let i = 0; i < todoListItems.length; i++) {
            if (todoListItems[i].id === todoId) {
                todoListItems[i].remove();
            }
        }
    });
};
