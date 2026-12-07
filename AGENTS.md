# 업무 말투 변환기 (`biztalk_antigravity`) — AGENTS.md

이 문서는 `biztalk_antigravity` 프로젝트를 개발할 때 Antigravity 에이전트가 항상 준수해야 하는 프로젝트 개요와 작업 규칙을 정의합니다.

---

## 1. 프로젝트 개요

- **서비스명**: 업무 말투 변환기 (One Day 바이브 코딩 프로젝트)
- **목적**: 사용자가 전달하고 싶은 원문을 편하게 입력하고 수신 대상(`상사/임원`, `타팀 동료`, `고객/외부`, `팀 내 동료`)을 선택하면, 상황에 알맞은 비즈니스 말투로 자동 변환해 주는 웹 서비스
- **핵심 참고 문서**:
  - [개요서_업무말투변환기.md](./개요서_업무말투변환기.md): 서비스 목적, 대상 사용자, 핵심 기능 요약
  - [PRD_업무말투변환기.md](./PRD_업무말투변환기.md): 완료 체크리스트, 기술 스택, 기능 범위, API 명세, 디렉토리 구조, 단계별 구현 순서
- **현재 프로젝트 상태**:
  - STEP 1(환경 준비), STEP 2(백엔드 구현 및 `solar-pro4` API 연동 검증), STEP 3(프론트엔드 구현 및 로컬 브라우저 E2E 검증)가 완료되었으며, Vercel 배포용 진입점(`api/index.py`), 루트 `requirements.txt`, `vercel.json`, `app.js`의 `API_BASE` 오리진 분기가 반영되었습니다.
  - STEP 4(GitHub 푸시 및 Vercel 환경 변수 `UPSTAGE_API_KEY` 등록·재배포 확인)가 남아 있습니다.

---

## 2. 기술 스택 및 목표 구조

### 기술 스택
- **Frontend**: HTML5, CSS3, JavaScript (ES6+) — 별도 프레임워크/번들러 미사용
- **Backend**: Python 3.11+, FastAPI, Uvicorn, Pydantic
- **AI 연동**: `langchain`, `langchain-upstage` (`ChatUpstage`), Upstage Solar-Pro4
- **환경 변수**: `python-dotenv` (`.env`의 `UPSTAGE_API_KEY`)
- **버전 관리 및 배포**: Git / GitHub, Vercel
- **에이전트 도구 (`.agents/`)**:
  - MCP 서버 (`.agents/mcp_config.json`): `github`, `context7`, `playwright`
  - 워크스페이스 스킬 (`.agents/skills/`): `frontend-design`, `karpathy-guidelines`

### 목표 디렉토리 구조 (`PRD_업무말투변환기.md` 기준)
```text
biztalk_antigravity/
├── .agents/                    # MCP 설정 및 프로젝트 스킬
├── .venv/                      # Python 가상환경 (Git 제외)
├── api/
│   └── index.py                # Vercel 서버리스 FastAPI 진입점
├── backend/
│   ├── main.py                 # FastAPI 앱, CORS, 정적 파일 라우팅
│   ├── routers/
│   │   └── convert.py          # /api/convert 라우터
│   ├── services/
│   │   └── tone_converter.py   # LangChain + Solar-Pro4 연동
│   ├── prompts/
│   │   └── templates.py        # 수신 대상별 프롬프트 템플릿
│   ├── models/
│   │   └── schemas.py          # Pydantic 요청/응답 스키마
│   └── requirements.txt
├── public/                     # 프론트엔드 (Vercel CDN이 정적 서빙)
│   ├── index.html
│   ├── css/style.css
│   └── js/app.js
├── .env                        # API 키 등 민감 정보 (Git 제외)
├── .gitignore
├── requirements.txt            # Vercel Python 런타임 의존성
├── vercel.json                 # Vercel 라우팅 및 함수 설정
├── AGENTS.md
├── PRD_업무말투변환기.md
└── 개요서_업무말투변환기.md
```

---

## 3. 핵심 개발 원칙 (Must Follow)

### 3-1. 완료 기준 우선 및 범위 제한 (Scope Discipline)
- **PRD 범위 엄수**: `PRD_업무말투변환기.md`의 완료 체크리스트와 필수 기능(`F-01`~`F-06`) 구현에 집중합니다.
- **제외 기능 임의 구현 금지**: 사용자가 명시적으로 요청하기 전까지 다음 기능은 추가하지 않습니다.
  - 로그인 / 회원 기능
  - 변환 이력 저장 및 DB 구성
  - 과도한 디자인 고도화 또는 불필요한 애니메이션
  - 복잡한 에러 재시도 로직 및 과도한 추상화
- **간결하고 정확한 변경**: `.agents/skills/karpathy-guidelines/SKILL.md`에 따라 요청된 범위에만 집중하고, 추측성 설정이나 불필요한 주변 코드 수정을 피합니다.

### 3-2. 조사 먼저, 구현 나중 (Research Before Coding)
- 외부 라이브러리(`fastapi`, `uvicorn`, `langchain`, `langchain-upstage` 등)나 Upstage API 연동 코드를 작성하기 전에 **반드시 `context7` MCP 또는 공식 문서로 최신 패키지 버전, import 경로, 클래스/메서드 사용법, 정확한 모델명을 먼저 확인**합니다.
- 참고: `개요서_업무말투변환기.md` 일부에 `Solar-Pro3` 표기가 있으나, 구현 명세인 `PRD_업무말투변환기.md`는 `Solar-Pro4`를 기준으로 합니다. 실제 API 호출 시 사용하는 정확한 모델 문자열(`solar-pro` 계열)은 구현 전 반드시 확인하고 사용자에게 공유합니다.
- 구현 중 모호한 요구사항(예: FastAPI 정적 파일 서빙과 Vercel 배포 경로의 관계)이 있으면 임의로 결정하지 말고 가정과 선택지를 먼저 설명합니다.

### 3-3. 버그는 분석 먼저, 수정 나중 (Diagnose Before Fixing)
- 에러 로그나 버그를 전달받으면 **코드를 바로 수정하지 말고 발생 원인과 영향 범위를 먼저 설명**합니다.
- 원인이 확인된 뒤 최소 범위로 수정하고, 수정 후 반드시 재현 테스트로 해결 여부를 검증합니다.

---

## 4. 영역별 구현 규칙

### 4-1. 백엔드 (FastAPI & LangChain)
- **엔드포인트 및 스키마**:
  - `GET /health`: `{"status": "ok"}` 반환
  - `POST /api/convert`:
    - 요청: `{"text": str, "target_audience": str}` (`text`는 1자 이상 필수, `target_audience`는 `boss` / `colleague` / `client` / `team` 중 하나)
    - 성공(`200`): `{"converted_text": str, "target_audience": str, "original_text": str}`
    - 유효성 오류(`422`) 및 LLM 호출 오류(`500`)에 대해 일관된 JSON 오류 응답 반환
  - `GET /docs`: Swagger UI 확인 가능해야 함
  - 정적 페이지(`index.html`) 서빙 및 CORS 미들웨어 설정 포함
- **의존성 관리**:
  - 가상환경(`.venv`) 생성 후 `backend/requirements.txt`에 버전을 명시하여 설치합니다.
  - 패키지 설치나 업그레이드 명령 실행 전에는 사용자에게 내용을 안내하고 확인을 받습니다.

### 4-2. 프론트엔드 (HTML / CSS / JS)
- **프레임워크 미사용**: 순수 HTML5, CSS3, ES6+ JavaScript만 사용합니다.
- **필수 UX 요소**:
  - 원문 입력창, 수신 대상 선택 버튼 4종(단일 선택 상태 시각화), `[변환하기]` 버튼, API 호출 중 로딩 표시, 결과 출력 영역, `[복사하기]` 버튼
- **API 주소 관리**: `app.js`의 `API_BASE`는 로컬(`http://localhost:8000`)과 배포 환경(Vercel) 전환이 쉽도록 명확히 분리·표기합니다.
- **디자인 가이드**: UI 레이아웃/스타일링 작업 시 `.agents/skills/frontend-design/SKILL.md`를 참고하되, PRD의 핵심 사용성을 해치지 않는 선에서 깔끔하게 구성합니다.

---

## 5. 보안, 환경 변수 및 Git 규칙

- **민감 정보 절대 보호**:
  - `.env` 파일의 내용을 읽거나, 터미널/응답에 출력하거나, Git에 커밋하지 않습니다.
  - `UPSTAGE_API_KEY`, `GITHUB_API_KEY`, `CONTEXT7_API_KEY` 등 모든 키는 환경 변수로만 참조하며 코드에 하드코딩하지 않습니다.
- **`.gitignore` 유지**:
  - `.env`, `.venv/`, `__pycache__/`, `*.pyc`, `.DS_Store`, `node_modules/`가 누락 없이 유지되도록 관리합니다.
- **Git 작업 주의**:
  - 사용자 확인 없이 임의로 커밋하거나 원격 저장소에 푸시하지 않습니다.

---

## 6. 검증 및 보고 규칙

- **구현 후 검증**:
  - 백엔드 수정 시: `uvicorn` 로컬 실행 후 `/health`, `/docs`, `/api/convert` 정상 케이스 및 잘못된 입력(`422`) 응답을 직접 확인합니다.
  - 프론트엔드/통합 수정 시: 브라우저 또는 `playwright` MCP를 활용해 입력 → 대상 선택 → 변환(로딩 표시 포함) → 결과 출력 → 복사 흐름과 CORS/콘솔 에러 여부를 확인합니다.
- **사실 기반 보고**:
  - 직접 실행해 확인한 파일 경로, 심볼명, 명령 결과만 보고합니다. 테스트하지 않은 항목은 미확인 상태로 명시합니다.
  - 모든 응답, 계획, 오류 분석은 한국어로 명확하고 간결하게 작성합니다.

## 7. @PRD_업무말투변환기.md 문서와 AGENTS.md 문서 항상 최신화 하기
  - 모든 변경사항이 발생하면 (예를 들어 기능이나 요구사항이 변경 되거나, 화면명세가 변경되거나, Source  Code가 변경 되거나 라이브러리 버전이 변경되면) 관련된 markdown 문서들도 반드시 업데이트 합니다. 
  - 구현이 완료된 사항들은 `@PRD_업무말투변환기.md\2. 완료 체크리스트`에 모두 체크표시를 해서 완료 되었음을 반드시 표시하세요.
  -`@PRD_업무말투변환기.md\8. 단계별 구현 순서` 에서도 단계별로 구현이 완료되면 체크표시를 해서 완료 되었음을 반드시 표시하세요.