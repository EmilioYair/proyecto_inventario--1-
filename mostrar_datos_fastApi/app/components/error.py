# app/components/error.py
class ApiError(Exception):
    def __init__(self, message, status_code=None, detail=None):
        self.message = message
        self.status_code = status_code
        self.detail = detail
        super().__init__(self.message)

def api_error_to_text(error: Exception) -> str:
    if isinstance(error, ApiError):
        return f"{error.message} (Código: {error.status_code})" if error.status_code else error.message
    return str(error)
