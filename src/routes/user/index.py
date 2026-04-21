from fastapi import APIRouter, status
from src.controllers.user_controller import UserController
from src.responses.user_response import UserResponseList, UserMessageResponse

router = APIRouter()

router.add_api_route(
    path="/",
    endpoint=UserController.get_users_controller,
    methods=["GET"],
    response_model=UserResponseList,
    summary="Tampilkan semua data pengguna"
)

router.add_api_route(
    path="/{username}",
    endpoint=UserController.get_user_controller,
    methods=["GET"],
    response_model=UserMessageResponse,
    status_code=status.HTTP_200_OK,
    summary="Tampilkan salah satu detail data pengguna"
)

router.add_api_route(
    path="/",
    endpoint=UserController.create_users_controller,
    methods=["POST"],
    response_model=UserMessageResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Buat data user baru"
)

router.add_api_route(
    path="/{username}",
    endpoint=UserController.update_user_controller,
    methods=["PATCH"],
    response_model=UserMessageResponse,
    status_code=status.HTTP_200_OK,
    summary="Mengubah data salah satu detail pengguna"
)

router.add_api_route(
    path="/{username}",
    endpoint=UserController.delete_user_controller,
    methods=["DELETE"],
    response_model=UserMessageResponse,
    status_code=status.HTTP_200_OK,
    summary="Menghapus data salah satu detail pengguna"
)