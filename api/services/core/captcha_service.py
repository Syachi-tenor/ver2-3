import random

class CaptchaService:
    # クイズ定義のマスターデータ
    QUIZZES = {
        "prime": {
            "title": "この中から「素数」をすべて選択してください。",
            "pool": [
                {"item": "2", "is_correct": True},
                {"item": "3", "is_correct": True},
                {"item": "5", "is_correct": True},
                {"item": "7", "is_correct": True},
                {"item": "11", "is_correct": True},
                {"item": "13", "is_correct": True},
                {"item": "4", "is_correct": False},
                {"item": "6", "is_correct": False},
                {"item": "9", "is_correct": False},
                {"item": "12", "is_correct": False},
                {"item": "15", "is_correct": False},
                {"item": "1", "is_correct": False}
            ]
        },
        "science": {
            "title": "この中から「理系科目」をすべて選んでください。",
            "pool": [
                {"item": "物理", "is_correct": True},
                {"item": "化学", "is_correct": True},
                {"item": "数学", "is_correct": True},
                {"item": "生物", "is_correct": True},
                {"item": "地学", "is_correct": True},
                {"item": "世界史", "is_correct": False},
                {"item": "日本史", "is_correct": False},
                {"item": "現代文", "is_correct": False},
                {"item": "古文", "is_correct": False},
                {"item": "政治経済", "is_correct": False}
            ]
        },
        "brass": {
            "title": "この中から「金管楽器」をすべて選んでください。",
            "pool": [
                {"item": "トランペット", "is_correct": True},
                {"item": "トロンボーン", "is_correct": True},
                {"item": "ホルン", "is_correct": True},
                {"item": "チューバ", "is_correct": True},
                {"item": "ユーフォニアム", "is_correct": True},
                {"item": "フルート", "is_correct": False},
                {"item": "クラリネット", "is_correct": False},
                {"item": "オーボエ", "is_correct": False},
                {"item": "サックス", "is_correct": False},
                {"item": "ファゴット", "is_correct": False}
            ]
        }
    }

    @classmethod
    def generate_quiz(cls) -> dict:
        """ランダムに1つのタイプを選び、9マスの選択肢をシャッフルして返却する"""
        quiz_type = random.choice(list(cls.QUIZZES.keys()))
        quiz_info = cls.QUIZZES[quiz_type]
        
        # 正解と不正解を混ぜて9マス分サンプリング（確実に正解・不正解が混ざるように調整）
        correct_pool = [item for item in quiz_info["pool"] if item["is_correct"]]
        incorrect_pool = [item for item in quiz_info["pool"] if not item["is_correct"]]
        
        # 正解から3~5個、残りを不正解から選んで計9個にする
        num_correct = random.randint(3, 5)
        selected_correct = random.sample(correct_pool, min(num_correct, len(correct_pool)))
        selected_incorrect = random.sample(incorrect_pool, 9 - len(selected_correct))
        
        final_tiles = selected_correct + selected_incorrect
        random.shuffle(final_tiles)
        
        return {
            "quiz_type": quiz_type,
            "title": quiz_info["title"],
            # フロントエンドには正解フラグを隠して、アイテムの配列だけ渡す
            "tiles": [tile["item"] for tile in final_tiles]
        }

    @classmethod
    def verify_answer(cls, quiz_type: str, client_tiles: list[str], selected_indices: list[int]) -> bool:
        """フロントエンドから送られてきた選択インデックスが完全に正しいか検証する"""
        if quiz_type not in cls.QUIZZES:
            return False
            
        quiz_info = cls.QUIZZES[quiz_type]
        
        # マスターのプールから正解アイテムのセットを作成
        correct_items = {item["item"] for item in quiz_info["pool"] if item["is_correct"]}
        
        for idx in range(9):
            item_name = client_tiles[idx]
            is_selected = idx in selected_indices
            should_be_correct = item_name in correct_items
            
            # 「選択されているのに不正解」または「選択されていないのに正解」なら認証失敗
            if is_selected != should_be_correct:
                return False
                
        return True
