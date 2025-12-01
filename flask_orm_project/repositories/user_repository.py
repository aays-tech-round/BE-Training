from models.model import db, User
from sqlalchemy import text

class UserRepository:
    """
    ORM repository for the User model.
    """
    # ADD USER
    def add(self, user: User) -> User:
        """
        Add a new user and return the created user with user_id.
        """
        db.session.add(user)
        db.session.commit()
        return user

    # GET ALL USERS
    def get_all(self) -> list[User]:
        """
        Retrieve all users 
        """
        return User.query.all()

    # GET USER BY ID
    def get_by_id(self, user_id: int) -> User | None:
        """
        Retrieve a user by user_id.
        """
        return User.query.filter_by(user_id=user_id).first()
