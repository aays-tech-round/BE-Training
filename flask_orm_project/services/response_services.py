
from models.model import Responses
from repositories.response_repository import ResponseRepository

class ResponseService:
    def __init__(self, repo: ResponseRepository = None):
        
        self.repo = repo or ResponseRepository()

    def create_response(self, response_value: str, user_id: int, question_id: int) -> Responses:
        if not response_value:
            raise ValueError("Response value is required")
        if not user_id:
            raise ValueError("User ID is required")
        if not question_id:
            raise ValueError("Question ID is required")

        response = Responses(response_value=response_value, user_id=user_id, question_id=question_id)
        return self.repo.add_response(response)

    def get_responses_by_question(self, question_id: int) -> list[Responses]:
        return self.repo.get_responses_by_question(question_id)
    
    