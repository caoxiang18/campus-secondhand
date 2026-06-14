import os
import uuid
from pathlib import Path

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status

from config import settings
from models.user import User
from routers.auth import get_current_user


router = APIRouter(
    prefix="/upload",
    tags=["文件上传"]
)


ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
MAX_IMAGE_SIZE = 5 * 1024 * 1024  # 5MB


def get_file_extension(filename: str) -> str:
    return Path(filename).suffix.lower()


@router.post("/product-image")
async def upload_product_image(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user)
):
    extension = get_file_extension(file.filename)

    if extension not in ALLOWED_IMAGE_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="只支持 jpg、jpeg、png、webp 格式的图片"
        )

    file_content = await file.read()

    if len(file_content) > MAX_IMAGE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="图片大小不能超过 5MB"
        )

    upload_dir = Path(settings.UPLOAD_DIR) / "products"
    upload_dir.mkdir(parents=True, exist_ok=True)

    new_filename = f"{uuid.uuid4().hex}{extension}"
    save_path = upload_dir / new_filename

    with open(save_path, "wb") as f:
        f.write(file_content)

    image_url = f"/uploads/products/{new_filename}"

    return {
        "code": 200,
        "message": "图片上传成功",
        "data": {
            "filename": new_filename,
            "image_url": image_url
        }
    }