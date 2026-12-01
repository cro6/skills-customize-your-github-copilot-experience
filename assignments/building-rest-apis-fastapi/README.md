# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI that manages tasks using HTTP methods, path parameters, query parameters, and request data validation.

## 📝 Tasks

### 🛠️ Set Up the FastAPI Application

#### Description
Start from the provided starter code and run a FastAPI application that exposes a root endpoint.

#### Requirements
Completed program should:

- Import and initialize `FastAPI`
- Run successfully with `uvicorn main:app --reload`
- Provide a `GET /` endpoint that returns a welcome message
- Use the starter code as the foundation for the API

### 🛠️ Read Task Data

#### Description
Create endpoints that return all tasks or one task selected by its ID.

#### Requirements
Completed program should:

- Define a `GET /tasks` endpoint that returns the in-memory task list
- Define a `GET /tasks/{task_id}` endpoint that accepts an integer task ID
- Return a 404 response when the requested task does not exist
- Support an optional `completed` query parameter for filtering tasks

### 🛠️ Create Tasks

#### Description
Accept validated JSON data and add new tasks to the in-memory task list.

#### Requirements
Completed program should:

- Define a Pydantic model for task input
- Require a non-empty `title` and provide a default of `False` for `completed`
- Define a `POST /tasks` endpoint that adds and returns the new task
- Assign each new task a unique integer ID
- Return HTTP status code 201 for a successful creation

### 🛠️ Update and Delete Tasks

#### Description
Complete the task API with operations that modify and remove existing tasks.

#### Requirements
Completed program should:

- Define a `PUT /tasks/{task_id}` endpoint that replaces a task's data
- Define a `DELETE /tasks/{task_id}` endpoint that removes an existing task
- Return a 404 response for an update or deletion of a missing task
- Return the updated task for successful updates and a 204 response for successful deletions
