import os
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from api.routers.v1 import auth
from api.core.config import settings

app = FastAPI(title="kikilog", version=settings.VERSION)

# テンプレートディレクトリの設定
templates = Jinja2Templates(directory=os.path.join(settings.BASE_DIR, "api", "templates"))

# ルーターの登録
app.include_router(auth.router)

# 開発用画面確認ルート（FastAPI最新仕様の引数配置へ完全最適化）
@app.get("/", response_class=HTMLResponse)
async def render_login_page(request: Request):
    return templates.TemplateResponse(
        request=request,  # 第1引数または独立したキーワード引数として必須
        name="login.html",
        context={}  # 必要な追加コンテキストがあればここに記述（requestは自動マージされます）
    )
