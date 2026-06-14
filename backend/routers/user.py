from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from routers.auth import get_current_user
from schemas.user_center import (
    UserCenterResponse,
    UserPasswordUpdate,
    UserProfileUpdate,
)
from utils.password import get_password_hash, verify_password


router = APIRouter(
    prefix="/users",
    tags=["用户中心"]
)


def require_admin(current_user: User):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="只有管理员可以执行该操作"
        )


@router.get("/me", response_model=UserCenterResponse)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user


@router.put("/me", response_model=UserCenterResponse)
def update_my_profile(
    profile_data: UserProfileUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if profile_data.phone is not None:
        current_user.phone = profile_data.phone

    if profile_data.email is not None:
        current_user.email = profile_data.email

    if profile_data.avatar is not None:
        current_user.avatar = profile_data.avatar

    db.commit()
    db.refresh(current_user)

    return current_user


@router.put("/me/password")
def update_my_password(
    password_data: UserPasswordUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not verify_password(password_data.old_password, current_user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="原密码错误"
        )

    if password_data.new_password != password_data.confirm_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="两次新密码输入不一致"
        )

    if password_data.old_password == password_data.new_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="新密码不能与原密码相同"
        )

    current_user.password_hash = get_password_hash(password_data.new_password)

    db.commit()

    return {
        "code": 200,
        "message": "密码修改成功，请重新登录",
        "data": None
    }


@router.get("/admin/all", response_model=List[UserCenterResponse])
def admin_list_users(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    require_admin(current_user)

    users = db.query(User).order_by(User.created_at.desc()).all()

    return users


@router.put("/admin/{user_id}/disable", response_model=UserCenterResponse)
def admin_disable_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    require_admin(current_user)

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用户不存在"
        )

    if user.id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="不能禁用自己的账号"
        )

    user.status = "disabled"

    db.commit()
    db.refresh(user)

    return user


@router.put("/admin/{user_id}/enable", response_model=UserCenterResponse)
def admin_enable_user(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    require_admin(current_user)

    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="用户不存在"
        )

    user.status = "normal"

    db.commit()
    db.refresh(user)

    return user