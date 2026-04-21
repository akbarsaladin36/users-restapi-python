from sqlalchemy.orm import Session
from fastapi import Depends
from src.config.database import get_db
from src.repositories.user_repository import UserRepository
from src.services.user_service import UserService
from src.inputs.user_input import UserCreateInput, UserUpdateInput

def get_user_service(db: Session = Depends(get_db)) -> UserService:
    repository = UserRepository(db)
    return UserService(repository)

class UserController:

    @staticmethod
    def get_users_controller(service: UserService = Depends(get_user_service)):
        return service.get_users_service()
    
    @staticmethod
    def get_user_controller(username: str, service: UserService = Depends(get_user_service)):
        return service.get_user_service(username)
    
    @staticmethod
    def create_users_controller(payload: UserCreateInput, service: UserService = Depends(get_user_service)):
        return service.create_user(payload)
    
    @staticmethod
    def update_user_controller(username: str, payload: UserUpdateInput, service: UserService = Depends(get_user_service)):
        return service.update_user(username, payload)
    
    @staticmethod
    def delete_user_controller(username: str, service: UserService = Depends(get_user_service)):
        return service.delete_user(username)
    
