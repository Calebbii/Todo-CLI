#!/usr/bin/env python3             // shebang

import json
import os
import sys
import time

TODO_FILE = "todos.json"

# Read the todos
def get_todos():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []
        

# Save Todos
def save_todos(todos):
    with open(TODO_FILE, "w") as file:
        json.dump(todos, file, indent=2)


# Add todo
def add_todo(task):
    todos = get_todos()

    todos.append({
        "id": int(time.time() * 1000),
        "task": task
    })

    save_todos(todos)
    print("Todo Added!")


# List Todos
def list_todos():
    todos = get_todos()

    if len(todos) == 0:
        print("Todos Not Found")

    print("\nOur Todos")

    for index, todo in enumerate(todos, start=1):
        print(f"{index}, {todo['task']}")




def delete_todo(index):
    todos = get_todos()

    if index < 1 or index > len(todos):
        print("Invalid Index")
        return
    
    removed = todos.pop(index - 1)
    save_todos(todos)

    print(f"Deleted: {removed['task']}")




# CLI Logic
if len(sys.argv) < 2:
    command = None
else:
    command = sys.argv[1]


input_text = " ".join(sys.argv[2:]) # Give us everthing from index 2 onwards


# Control Flow => add, list, delete
if command == "add":
    add_todo(input_text)

elif command == "list":
    list_todos()

elif command == "delete":
    if len(sys.argv) < 3:
        print("Please provide the todo number to delete.")
    else:
        delete_todo(int(sys.argv[2]))

else:
    print("""
          Usage:
          python todo.py add "Task Name"
          python todo.py list
          python todo.py delete <No>
          """)



