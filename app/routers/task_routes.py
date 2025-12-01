from flask_restx import Namespace, Resource, fields
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import request
from app.controllers.task_controller import TaskController

# Create namespace
task_ns = Namespace('tasks', description='Task operations')

# Request/Response models for Swagger
task_model = task_ns.model('Task', {
    'id': fields.Integer(description='Task ID'),
    'title': fields.String(required=True, description='Task title'),
    'description': fields.String(description='Task description'),
    'completed': fields.Boolean(description='Completion status'),
    'created_at': fields.String(description='Creation timestamp'),
    'updated_at': fields.String(description='Update timestamp'),
    'user_id': fields.Integer(description='User ID')
})

task_create_model = task_ns.model('TaskCreate', {
    'title': fields.String(required=True, description='Task title'),
    'description': fields.String(description='Task description'),
    'completed': fields.Boolean(description='Completion status', default=False)
})

task_update_model = task_ns.model('TaskUpdate', {
    'title': fields.String(description='Task title'),
    'description': fields.String(description='Task description'),
    'completed': fields.Boolean(description='Completion status')
})

pagination_model = task_ns.model('Pagination', {
    'page': fields.Integer(description='Current page'),
    'per_page': fields.Integer(description='Items per page'),
    'total': fields.Integer(description='Total items'),
    'pages': fields.Integer(description='Total pages'),
    'has_next': fields.Boolean(description='Has next page'),
    'has_prev': fields.Boolean(description='Has previous page')
})

tasks_response_model = task_ns.model('TasksResponse', {
    'tasks': fields.List(fields.Nested(task_model)),
    'pagination': fields.Nested(pagination_model)
})

task_response_model = task_ns.model('TaskResponse', {
    'task': fields.Nested(task_model)
})


@task_ns.route('')
class TaskList(Resource):
    @jwt_required()
    @task_ns.doc(security='Bearer Auth')
    @task_ns.param('page', 'Page number', type='integer', default=1)
    @task_ns.param('per_page', 'Items per page', type='integer', default=10)
    @task_ns.param('completed', 'Filter by completed status', type='boolean')
    @task_ns.marshal_with(tasks_response_model)
    @task_ns.doc(description='Get all tasks with pagination and filtering')
    def get(self):
        """Get all tasks for the authenticated user"""
        # Identity is stored as string in JWT, cast to int for DB operations
        user_id = int(get_jwt_identity())
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 10))
        completed = request.args.get('completed')
        completed = None if completed is None else completed.lower() == 'true'
        
        response, status_code = TaskController.get_all_tasks(user_id, page, per_page, completed)
        return response, status_code

    @jwt_required()
    @task_ns.expect(task_create_model)
    @task_ns.marshal_with(task_response_model, code=201)
    @task_ns.doc(security='Bearer Auth', description='Create a new task')
    def post(self):
        """Create a new task"""
        user_id = int(get_jwt_identity())
        data = request.get_json()
        response, status_code = TaskController.create_task(user_id, data)
        return response, status_code


@task_ns.route('/<int:task_id>')
class Task(Resource):
    @jwt_required()
    @task_ns.marshal_with(task_response_model)
    @task_ns.doc(security='Bearer Auth', description='Get a specific task')
    def get(self, task_id):
        """Get a specific task by ID"""
        user_id = int(get_jwt_identity())
        response, status_code = TaskController.get_task(task_id, user_id)
        return response, status_code

    @jwt_required()
    @task_ns.expect(task_update_model)
    @task_ns.marshal_with(task_response_model)
    @task_ns.doc(security='Bearer Auth', description='Update a task')
    def put(self, task_id):
        """Update a task"""
        user_id = int(get_jwt_identity())
        data = request.get_json()
        response, status_code = TaskController.update_task(task_id, user_id, data)
        return response, status_code

    @jwt_required()
    @task_ns.doc(security='Bearer Auth', description='Delete a task')
    @task_ns.response(200, 'Task deleted successfully')
    def delete(self, task_id):
        """Delete a task"""
        user_id = int(get_jwt_identity())
        response, status_code = TaskController.delete_task(task_id, user_id)
        return response, status_code
