import os
from configparser import ConfigParser

class Settings:
    def __init__(self):
        self.BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        
        # INIファイルからバージョン読み込み
        self.config_ini = ConfigParser()
        self.config_ini.read(os.path.join(self.BASE_DIR, "config", "app_config.ini"))
        self.VERSION = self.config_ini.get("app", "version", fallback="2.3")
        
        # データベース（JSON）のパス
        self.USERS_JSON_PATH = os.path.join(self.BASE_DIR, "data", "identities", "users.json")

settings = Settings()
