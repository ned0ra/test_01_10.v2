# from app.models import UserModel
from app.auth import is_logged_in
from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.data.db import get_db_session
from typing import List
from app.adm_models import GiveUserAccessModel
from app.crud.user import fetch_users
from app.adm_models.users import UsersListResponse, UserResponse
from fastapi import Query
from typing import Optional

api_router = APIRouter()


@api_router.get('/', response_model=UsersListResponse)
async def get_users(
    page: int = Query(0, ge=0, description="Номер страницы (начинается с 0)"),
    page_size: int = Query(50, ge=1, le=100, description="Размер страницы (1-100)"),
    username: Optional[str] = Query(None, description="Фильтр по username"),
    # _: bool = Depends(is_logged_in),
    session: AsyncSession = Depends(get_db_session)
) -> UsersListResponse:
    """
    Получить список всех пользователей из базы данных
    :param _:
    :return: список пользователей
    """
    # users = await fetch_users(session)
    # raise NotImplemented

    users, total_count = await fetch_users(
        session, 
        username=username,
        page=page,
        page_size=page_size
    )
    
    return UsersListResponse(
        users=users,
        total_count=total_count,
        page=page,
        page_size=page_size,
        total_pages=(total_count + page_size - 1) // page_size  
    )


@api_router.put('/{user_id}/access')
async def give_user_access(
    data: GiveUserAccessModel,
    _: bool = Depends(is_logged_in),
    session: AsyncSession = Depends(get_db_session)
):
    """
    Выдать пользователю права на продукт
    :param _:
    :param data: входные данные
    :param session: подключение к бд
    :return:
    """
    raise NotImplemented