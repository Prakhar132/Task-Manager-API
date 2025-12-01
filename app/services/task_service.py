from app import db
from app.models.task import Task
from app.utils.helpers import paginate_query
from app.utils.validators import validate_task_data

class TaskService:
    """Service for task business logic"""
    
    @staticmethod
    def get_all_tasks(user_id: int, page: int = 1, per_page: int = 10, completed: bool = None) -> tuple:
        """
        Get all tasks for a user with pagination and filtering
        
        Args:
            user_id: User ID
            page: Page number
            per_page: Items per page
            completed: Filter by completed status (None for all)
        
        Returns:
            Tuple of (tasks, pagination_info)
        """
        query = Task.query.filter_by(user_id=user_id)
        
        # Filter by completed status if provided
        if completed is not None:
            query = query.filter_by(completed=completed)
        
        # Order by created_at descending
        query = query.order_by(Task.created_at.desc())
        
        return paginate_query(query, page, per_page)
    
    @staticmethod
    def get_task_by_id(task_id: int, user_id: int) -> tuple:
        """
        Get a specific task by ID
        
        Args:
            task_id: Task ID
            user_id: User ID (for authorization)
        
        Returns:
            Tuple of (success: bool, task: Task or None, error: str or None)
        """
        task = Task.query.get(task_id)
        
        if not task:
            return False, None, "Task not found"
        
        if task.user_id != user_id:
            return False, None, "Unauthorized access to task"
        
        return True, task, None
    
    @staticmethod
    def create_task(user_id: int, title: str, description: str = None, completed: bool = False) -> tuple:
        """
        Create a new task
        
        Args:
            user_id: User ID
            title: Task title
            description: Task description
            completed: Completion status
        
        Returns:
            Tuple of (success: bool, task: Task or None, error: str or None)
        """
        # Validate task data
        is_valid, error = validate_task_data({'title': title})
        if not is_valid:
            return False, None, error
        
        try:
            task = Task(
                title=title,
                description=description,
                completed=completed,
                user_id=user_id
            )
            db.session.add(task)
            db.session.commit()
            return True, task, None
        except Exception as e:
            db.session.rollback()
            return False, None, f"Error creating task: {str(e)}"
    
    @staticmethod
    def update_task(task_id: int, user_id: int, **kwargs) -> tuple:
        """
        Update a task
        
        Args:
            task_id: Task ID
            user_id: User ID (for authorization)
            **kwargs: Fields to update (title, description, completed)
        
        Returns:
            Tuple of (success: bool, task: Task or None, error: str or None)
        """
        success, task, error = TaskService.get_task_by_id(task_id, user_id)
        if not success:
            return False, None, error
        
        # Validate title if provided
        if 'title' in kwargs:
            is_valid, error = validate_task_data({'title': kwargs['title']})
            if not is_valid:
                return False, None, error
        
        try:
            # Update fields
            if 'title' in kwargs:
                task.title = kwargs['title']
            if 'description' in kwargs:
                task.description = kwargs['description']
            if 'completed' in kwargs:
                task.completed = kwargs['completed']
            
            db.session.commit()
            return True, task, None
        except Exception as e:
            db.session.rollback()
            return False, None, f"Error updating task: {str(e)}"
    
    @staticmethod
    def delete_task(task_id: int, user_id: int) -> tuple:
        """
        Delete a task
        
        Args:
            task_id: Task ID
            user_id: User ID (for authorization)
        
        Returns:
            Tuple of (success: bool, error: str or None)
        """
        success, task, error = TaskService.get_task_by_id(task_id, user_id)
        if not success:
            return False, error
        
        try:
            db.session.delete(task)
            db.session.commit()
            return True, None
        except Exception as e:
            db.session.rollback()
            return False, f"Error deleting task: {str(e)}"

