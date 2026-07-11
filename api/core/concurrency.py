class HTTPException409(Exception):
    def __init__(self, detail: str = "Conflict detected. Data was modified by another process."):
        self.detail = detail
