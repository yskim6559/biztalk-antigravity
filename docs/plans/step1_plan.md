# STEP 1. 환경 준비 구현 계획

`PRD_업무말투변환기.md`의 **8. 단계별 구현 순서 > STEP 1. 환경 준비**를 수행하기 위한 계획입니다.

---

## 1. 사전 조사 결과 (`context7` 및 PyPI 확인)

- **현재 환경 확인**
  - Python: `3.12.10` (PRD 요구사항 3.11+ 충족)
  - Git 원격 저장소(`origin`): `biztalk-antigravity.git` 연결 확인됨 (STEP 1-1 충족)
  - `.env`: 루트 경로에 파일 존재 확인됨 (보안 규칙상 내용 열람/출력/수정 금지 — `UPSTAGE_API_KEY` 설정 여부는 사용자가 직접 확인)
- **라이브러리/모델 조사 (`context7` & PyPI)**
  - Upstage 공식 문서(`console.upstage.ai`) 기준 Solar Pro 4 모델 ID는 소문자 **`solar-pro4`** 입니다. (PRD STEP 2 참고 코드의 `solar-Pro4` 대소문자 표기는 STEP 2 구현 시 확인 후 적용 예정)
  - LangChain Upstage 연동 패키지는 `langchain-upstage` (`ChatUpstage`)입니다.
  - 조사된 최신 버전:
    - `fastapi==0.165.0`
    - `uvicorn==0.55.0`
    - `langchain==1.5.2`
    - `langchain-upstage==0.7.7`
    - `python-dotenv==1.2.4`
    - `pydantic==2.14.3`
  - > **유의사항**: `langchain-upstage==0.7.7`과 `langchain==1.5.2` 간 `langchain-core` 의존성 충돌이 발생할 경우, `pip install` 시 호환 가능한 버전 범위로 조정한 뒤 `pip check`로 무결성을 검증할 예정입니다.

---

## 2. 작업 단계 및 영향 범위

1. **디렉토리 구조 생성 (STEP 1-2)**
   - 생성 대상:
     - `backend/routers/`
     - `backend/services/`
     - `backend/prompts/`
     - `backend/models/`
     - `frontend/css/`
     - `frontend/js/`
   - (참고: STEP 2/3 대상인 실제 `.py`, `.html`, `.css`, `.js` 소스 코드는 이번 STEP 1 범위에서 작성하지 않습니다.)
2. **`.gitignore` 보완 (STEP 1-3)**
   - 대상 파일: `.gitignore`
   - 추가 항목: `.venv/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/` (기존 `.env` 유지)
3. **`backend/requirements.txt` 작성 (STEP 1-5)**
   - 대상 파일: `backend/requirements.txt`
   - 조사된 최신 패키지 버전 명시 (`fastapi`, `uvicorn`, `langchain`, `langchain-upstage`, `python-dotenv`, `pydantic`)
4. **가상환경 생성 및 의존성 설치 (STEP 1-6)** *(사전 승인 필요 / 네트워크 접근 필요)*
   - `python3 -m venv .venv` 실행
   - `.venv/bin/pip install -r backend/requirements.txt` 실행
   - `.venv/bin/pip check` 및 주요 패키지 import 확인으로 검증
5. **문서 최신화 (`AGENTS.md` 규칙 7 준수)**
   - 대상 파일: `PRD_업무말투변환기.md`
   - `8. 단계별 구현 순서 > STEP 1. 환경 준비` 및 `2. 완료 체크리스트` 중 STEP 1으로 완료된 항목 체크 표시 (`[x]`)
     - 단, `.env` 내부 키 유효성은 본인이 확인하거나 STEP 2 API 연동 시 최종 검증합니다.
