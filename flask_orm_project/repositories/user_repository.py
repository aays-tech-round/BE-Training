from models.model import db, User
from sqlalchemy import text

class UserRepository:
    """
    Repository for performing database operations on the User model.
    """

    def add(self, user: User) -> User:
        """
        Add a new user to the database and return the user with its assigned user_id.
        """
        sql = text("""
            INSERT INTO app_users (user_name, email, role)
            VALUES (:user_name, :email, :role)
            RETURNING user_id;
        """)
        result = db.session.execute(sql, {
            "user_name": user.user_name,
            "email": user.email,
            "role": user.role
        })
        db.session.commit()

        # Assign returned ID to user object
        user.user_id = result.scalar()  
        return user

#get all users
    def get_all(self) -> list[User]:
        """
        Fetch all users from the database.
        """
        sql = text("SELECT user_id, user_name, email, role FROM app_users")
        result = db.session.execute(sql)
        rows = result.fetchall()

        return [
            User(user_id=row[0], user_name=row[1], email=row[2], role=row[3])
            for row in rows
        ]


#get user info through user_id
    def get_by_id(self, user_id: int) -> User | None:
        """
        Fetch a single user by ID. Returns None if the user is not found.
        """
        sql = text("""
            SELECT user_id, user_name, email, role
            FROM app_users
            WHERE user_id = :user_id
        """)
        result = db.session.execute(sql, {"user_id": user_id})
        row = result.fetchone()

        if row:
            return User(user_id=row[0], user_name=row[1], email=row[2], role=row[3])
        return None
