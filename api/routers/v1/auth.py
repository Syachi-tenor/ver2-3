from fastapi import APIRouter, HTTPException, status
from api.schemas.auth_schema import RegisterRequest
from api.repositories.auth_repository import AuthRepository
from api.services.core.captcha_service import CaptchaService
from api.core.concurrency import HTTPException409

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])
auth_repo = AuthRepository()

@router.get("/captcha")
async def get_captcha():
    """フロントエンドにランダムなクイズと9マスのパネルデータを供給する"""
    return CaptchaService.generate_quiz()

@router.post("/register")
async def register(payload: RegisterRequest):
    try:
        # 1. バックエンド側での強固なロボットクイズ検証
        is_human = CaptchaService.verify_answer(
            quiz_type=payload.quiz_type,
            client_tiles=payload.client_tiles,
            selected_indices=payload.selected_indices
        )
        if not is_human:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="🤖 ロボット確認に失敗しました。もう一度やり直してください。"
            )

        # 2. ユーザー重複チェック
        user, version = auth_repo.find_by_username(payload.username)
        if user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="このユーザー名は既に存在します。"
            )
        
        # 新規ユーザーデータ構築
        new_user = {
            "username": payload.username,
            "password": payload.password,
            "secret_question": payload.secret_question,
            "secret_answer": payload.secret_answer,
            "role": "user",
            "is_frozen": False,
            "failed_attempts": 0,
            "profile": {
                "display_name": payload.username,
                "bio": "",
                "icon_url": "",
                "spotify_token": ""
            }
        }
        
        auth_repo.create_user(payload.username, new_user, version)
        return {"status": "success", "message": "アカウントが正常に作成されました！"}
        
    except HTTPException409 as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=e.detail)
