from app.services.task_service import TaskService

class TaskController:
    """Controller for task endpoints"""
    
    @staticmethod
    def get_all_tasks(user_id: int, page: int = 1, per_page: int = 10, completed: bool = None) -> tuple:
        """
        Handle get all tasks request
        
        Args:
            user_id: Authenticated user ID
            page: Page number
            per_page: Items per page
            completed: Filter by completed status
        
        Returns:
            Tuple of (response_dict, status_code)
        """
        tasks, pagination_info = TaskService.get_all_tasks(user_id, page, per_page, completed)
        
        return {
            'tasks': [task.to_dict() for task in tasks],
            'pagination': pagination_info
        }, 200
    
    @staticmethod
    def get_task(task_id: int, user_id: int) -> tuple:
        """
        Handle get task by ID request
        
        Args:
            task_id: Task ID
            user_id: Authenticated user ID
        
        Returns:
            Tuple of (response_dict, status_code)
        """
        success, task, error = TaskService.get_task_by_id(task_id, user_id)
        
        if not success:
            status_code = 404 if 'not found' in error.lower() else 403
            return {'message': error}, status_code
        
        return {'task': task.to_dict()}, 200
    
    @staticmethod
    def create_task(user_id: int, data: dict) -> tuple:
        """
        Handle create task request
        
        Args:
            user_id: Authenticated user ID
            data: Request data containing title, description, completed
        
        Returns:
            Tuple of (response_dict, status_code)
        """
        title = data.get('title', '').strip()
        description = data.get('description', '').strip() or None
        completed = data.get('completed', False)
        
        success, task, error = TaskService.create_task(user_id, title, description, completed)
        
        if not success:
            return {'message': error}, 400
        
        return {'message': 'Task created successfully', 'task': task.to_dict()}, 201
    
    @staticmethod
    def update_task(task_id: int, user_id: int, data: dict) -> tuple:
        """
        Handle update task request
        
        Args:
            task_id: Task ID
            user_id: Authenticated user ID
            data: Request data containing fields to update
        
        Returns:
            Tuple of (response_dict, status_code)
        """
        # Prepare update data
        update_data = {}
        if 'title' in data:
            update_data['title'] = data['title'].strip()
        if 'description' in data:
            update_data['description'] = data['description'].strip() if data['description'] else None
        if 'completed' in data:
            update_data['completed'] = bool(data['completed'])
        
        if not update_data:
            return {'message': 'No fields to update'}, 400
        
        success, task, error = TaskService.update_task(task_id, user_id, **update_data)
        
        if not success:
            status_code = 404 if 'not found' in error.lower() else 403
            return {'message': error}, status_code
        
        return {'message': 'Task updated successfully', 'task': task.to_dict()}, 200
    
    @staticmethod
    def delete_task(task_id: int, user_id: int) -> tuple:
        """
        Handle delete task request
        
        Args:
            task_id: Task ID
            user_id: Authenticated user ID
        
        Returns:
            Tuple of (response_dict, status_code)
        """
        success, error = TaskService.delete_task(task_id, user_id)
        
        if not success:
            status_code = 404 if 'not found' in error.lower() else 403
            return {'message': error}, status_code
        
        return {'message': 'Task deleted successfully'}, 200

