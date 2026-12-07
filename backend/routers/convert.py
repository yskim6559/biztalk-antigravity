from fastapi import APIRouter, HTTPException

from models.schemas import ConvertRequest, ConvertResponse
from services.tone_converter import convert_tone

router = APIRouter()


@router.post("/convert", response_model=ConvertResponse)
async def convert_message(request: ConvertRequest) -> ConvertResponse:
    """원문과 수신 대상을 받아 비즈니스 말투로 변환된 결과를 반환한다."""
    try:
        converted_text = await convert_tone(request.text, request.target_audience)
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="LLM API 호출 중 오류가 발생했습니다.",
        ) from exc

    return ConvertResponse(
        converted_text=converted_text,
        target_audience=request.target_audience,
        original_text=request.text,
    )
