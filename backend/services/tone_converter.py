import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_upstage import ChatUpstage

from models.schemas import TargetAudience
from prompts.templates import PROMPTS

ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
MODEL_NAME = "solar-pro4"

load_dotenv(dotenv_path=ENV_PATH)


async def convert_tone(text: str, target_audience: TargetAudience) -> str:
    """수신 대상에 맞는 시스템 프롬프트를 적용해 Upstage Solar-Pro4로 말투를 변환한다."""
    if not os.getenv("UPSTAGE_API_KEY"):
        raise RuntimeError("UPSTAGE_API_KEY is not configured.")

    system_prompt = PROMPTS[target_audience]
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{text}"),
        ]
    )
    llm = ChatUpstage(model=MODEL_NAME)
    chain = prompt | llm

    response = await chain.ainvoke({"text": text})
    converted = str(response.content).strip()
    if not converted:
        raise RuntimeError("Empty response from LLM.")
    return converted
