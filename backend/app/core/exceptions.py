"""
全局异常处理模块。

统一处理 FastAPI 应用中的各类异常，返回标准 JSON 错误响应。
"""
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException


class AppException(Exception):
    """应用自定义异常基类。"""

    def __init__(self, message: str, status_code: int = 400, detail: dict | None = None):
        self.message = message
        self.status_code = status_code
        self.detail = detail or {}


class NotFoundException(AppException):
    """资源未找到异常。"""

    def __init__(self, resource: str, identifier: str):
        super().__init__(
            message=f"{resource} 未找到: {identifier}",
            status_code=404,
            detail={"resource": resource, "identifier": identifier},
        )


class ValidationException(AppException):
    """业务校验异常。"""

    def __init__(self, message: str, detail: dict | None = None):
        super().__init__(message=message, status_code=422, detail=detail)


class AIException(AppException):
    """AI 层异常（LLM 调用失败、Embedding 失败等）。"""

    def __init__(self, message: str, provider: str = "", detail: dict | None = None):
        super().__init__(
            message=message,
            status_code=502,
            detail={"provider": provider, **(detail or {})},
        )


# ── 异常处理器注册函数 ──


def register_exception_handlers(app):
    """注册全局异常处理器到 FastAPI app。"""

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(request: Request, exc: StarletteHTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": exc.detail,
                "code": exc.status_code,
                "path": str(request.url.path),
            },
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        return JSONResponse(
            status_code=422,
            content={
                "error": "请求参数校验失败",
                "code": 422,
                "path": str(request.url.path),
                "detail": exc.errors(),
            },
        )

    @app.exception_handler(AppException)
    async def app_exception_handler(request: Request, exc: AppException):
        return JSONResponse(
            status_code=exc.status_code,
            content={
                "error": exc.message,
                "code": exc.status_code,
                "path": str(request.url.path),
                "detail": exc.detail,
            },
        )

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        return JSONResponse(
            status_code=500,
            content={
                "error": "服务器内部错误",
                "code": 500,
                "path": str(request.url.path),
            },
        )
