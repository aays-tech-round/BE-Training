from models.model import User
from repositories.user_repository import UserRepository

class UserService:
    """
    Service layer for User-related business logic.
    Uses UserRepository for database operations.
    """

    def __init__(self):
        self.repo = UserRepository()  # Repository instance

    def create_user(self, user_name: str, email: str, role: str) -> User:
        """
        Create a new user after validating inputs.
        Raises ValueError if required fields are missing.
        """
        if not user_name:
            raise ValueError("User name is required")
        if not email:
            raise ValueError("Email is required")
        if not role:
            raise ValueError("Role is required")

        new_user = User(user_name=user_name, email=email, role=role)
        return self.repo.add(new_user)

    def get_all_users(self) -> list[User]:
        """
        Return all users from the database.
        """
        return self.repo.get_all()

    def get_user_by_id(self, user_id: int) -> User:
        """
        Return a user by ID.
        Raises ValueError if user not found.
        """
        user = self.repo.get_by_id(user_id)
        if not user:
            raise ValueError(f"User with id {user_id} not found")
        return user
