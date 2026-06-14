from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from config import settings
from database import Base, engine
from routers import auth, category, product, order, favorite, message, upload, user, admin
import models


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="校园二手交易系统后端接口"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

app.include_router(auth.router, prefix="/api")
app.include_router(category.router, prefix="/api")
app.include_router(product.router, prefix="/api")
app.include_router(order.router, prefix="/api")
app.include_router(favorite.router, prefix="/api")
app.include_router(message.router, prefix="/api")
app.include_router(upload.router, prefix="/api")
app.include_router(user.router, prefix="/api")
app.include_router(admin.router, prefix="/api")

@app.get("/")
def root():
    return {
        "code": 200,
        "message": "Campus Secondhand Trading System API is running.",
        "data": {
            "app_name": settings.APP_NAME,
            "version": settings.APP_VERSION
        }
    }


@app.get("/health")
def health_check():
    return {
        "code": 200,
        "message": "ok",
        "data": {
            "status": "running"
        }
    }