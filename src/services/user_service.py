from fastapi import HTTPException, status
from src.repositories.user_repository import UserRepository
from src.responses.user_response import UserResponse, UserResponseList, UserMessageResponse
from src.inputs.user_input import UserCreateInput, UserUpdateInput

class UserService:

    def __init__(self, userRepository: UserRepository):
        self.userRepository = userRepository

    def get_users_service(self) -> UserResponseList:
        users = self.userRepository.get_users()

        if users is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Data pengguna kosong / tidak ada!"
            )
        
        return UserResponseList(
            status_code=status.HTTP_200_OK,
            message="Data semua pengguna berhasil ditampilkan",
            data=users
        )
    
    def get_user_service(self, username: str) -> UserMessageResponse:
        user = self.userRepository.get_user(username)

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Data pengguna tidak ada / kosong!"
            )
        
        return UserMessageResponse(
            status_code=status.HTTP_200_OK,
            message="Data pengguna tersebut berhasil ditampilkan",
            data=user
        )
    
    def create_user(self, payload = UserCreateInput) -> UserMessageResponse:
        user_data = payload.model_dump()

        user = self.userRepository.create_user(user_data)

        return UserMessageResponse(
            status_code=status.HTTP_200_OK,
            message="Data user baru telah berhasil dibuat",
            data=user
        )

    def update_user(self, username: str, payload = UserUpdateInput) -> UserMessageResponse:
        user = self.userRepository.get_user(username)

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Data user tidak ada / tidak dapat ditampilkan"
            )
        
        update_data = payload.model_dump()

        update_user = self.userRepository.update_user(user, update_data)

        return UserMessageResponse(
            status_code=status.HTTP_200_OK,
            message="Data user tersebut berhasil diupdate",
            data=update_user
        )

    
    def delete_user(self, username: str) -> UserMessageResponse:
        user = self.userRepository.get_user(username)

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Data user tidak ada / tidak dapat ditampilkan"
            )

        self.userRepository.delete_user(user)

        return UserMessageResponse(
            status_code=status.HTTP_200_OK,
            message="Data user tersebut berhasil dihapus"
        )