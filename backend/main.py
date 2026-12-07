from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles

from routers import convert

_DEFAULT_FRONTEND_DIR = Path(__file__).resolve().parent.parent / "public"
FRONTEND_DIR = (
    _DEFAULT_FRONTEND_DIR
    if _DEFAULT_FRONTEND_DIR.is_dir()
    else Path.cwd() / "public"
)

app = FastAPI(title="업무 말투 변환기 API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 배포 시 실제 도메인으로 변경
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    """요청 유효성 검증 실패 시 일관된 JSON 오류 응답을 반환한다."""
    first_error = exc.errors()[0] if exc.errors() else {}
    loc = first_error.get("loc", [])
    field = loc[-1] if loc else None
    error_type = first_error.get("type", "")

    if field == "text" and error_type in {"missing", "string_too_short"}:
        detail = "text 필드는 필수입니다."
    else:
        detail = first_error.get("msg", "잘못된 요청입니다.").removeprefix("Value error, ")

    return JSONResponse(status_code=422, content={"detail": detail})


@app.get("/health")
async def health_check() -> dict[str, str]:
    """서버 상태 확인용 헬스 체크 엔드포인트."""
    return {"status": "ok"}


app.include_router(convert.router, prefix="/api")


@app.get("/", include_in_schema=False)
async def serve_index():
    """프론트엔드 메인 페이지(index.html)를 서빙한다."""
    index_path = FRONTEND_DIR / "index.html"
    if index_path.is_file():
        return FileResponse(index_path)
    # Vercel에서는 public/ 파일이 함수 번들이 아닌 CDN에만 올라가므로,
    # CDN이 서빙하는 /index.html로 보낸다.
    return RedirectResponse(url="/index.html", status_code=307)


for subdir in ("css", "js"):
    static_path = FRONTEND_DIR / subdir
    if static_path.is_dir():
        app.mount(
            f"/{subdir}",
            StaticFiles(directory=static_path),
            name=subdir,
        )
