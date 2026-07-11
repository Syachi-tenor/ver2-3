import json
import os
import fcntl
from api.core.concurrency import HTTPException409

class BaseRepository:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def _read_data(self) -> dict:
        # ファイルが存在しない、またはファイルサイズが完全にゼロの場合の初期化
        if not os.path.exists(self.file_path) or os.path.getsize(self.file_path) == 0:
            return {"_version": 1, "data": {}}
        
        with open(self.file_path, "r", encoding="utf-8") as f:
            fcntl.flock(f, fcntl.LOCK_SH)
            try:
                content = json.load(f)
                # ファイルが空のオブジェクト {} などで、必須キーが存在しない場合に自動補完する堅牢なフォールバック
                if not isinstance(content, dict):
                    content = {}
                if "_version" not in content:
                    content["_version"] = 1
                if "data" not in content:
                    content["data"] = {}
                return content
            except json.JSONDecodeError:
                # 万が一JSONパースに失敗した場合も安全に初期化
                return {"_version": 1, "data": {}}
            finally:
                fcntl.flock(f, fcntl.LOCK_UN)

    def _write_data(self, full_data: dict, current_version: int):
        # 楽観的ロックの検証
        if full_data.get("_version", 1) != current_version:
            raise HTTPException409("他のプロセスによってデータが更新されました。リトライしてください。")
        
        # バージョンをインクリメント
        full_data["_version"] = current_version + 1
        
        with open(self.file_path, "w", encoding="utf-8") as f:
            fcntl.flock(f, fcntl.LOCK_EX)
            try:
                json.dump(full_data, f, ensure_ascii=False, indent=4)
            finally:
                fcntl.flock(f, fcntl.LOCK_UN)
