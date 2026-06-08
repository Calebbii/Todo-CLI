#!/usr/bin/env node              // shebang

const { Console } = require('console');
const fs = require('fs');
const path = "./todos.json" // todos are stored

// Read todos
function getTodos() {
    const data = fs.readFileSync(path);
    return JSON.parse(data);
}

// Save Todos
function saveTodos(todos) {
    fs.writeFileSync(path, JSON.stringify(todos, null, 2))
}

// Add Todo
function addTodo(task) {
    const todos = getTodos();
    todos.push({ id: Date.now(), task});
    saveTodos(todos);
    console.log("Todo Added!")
}

// List Todo
function listTodos() {
    const todos = getTodos();
    if (todos.length === 0){
        console.log("No todos Found!")
    }
    console.log("\n Our Todos")
    todos.forEach((todo,index) => {
        console.log(`${index + 1}. ${todo.task}`);
    })
}

// Delete Todos
function deleteTodo(index) {
    const todos = getTodos();

    if (!todos[index - 1 ] ){
        console.log("Invalid Index")
        return
    }

    todos.splice(index - 1, 1);
    saveTodos(todos)

}


// CLI Logic
const command = process.argv[2] // Get the commands
const input = process.argv.slice(3).join(' ') // getting everything and joining it into one string

// Control Flow
switch (command){
    case 'add':
        addTodo(input);
        break;
    
    case 'list':
        listTodos();
        break;

    case 'delete':
        deleteTodo(Number(process.argv[3]));


    default:
        console.log( `
        node todo.js add "Task name"
        node todo.js list
        node todo.js delete <No>
        `)
}