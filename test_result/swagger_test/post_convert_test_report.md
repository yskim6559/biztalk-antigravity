# Swagger UI `POST /api/convert` 자동 테스트 결과 보고서

- **테스트 일시**: 2026-12-04 17:43 ~ 17:48 (KST)
- **테스트 대상**: `http://localhost:8000/docs` (`POST /api/convert`)
- **테스트 도구**: Playwright MCP (Headless Chromium)
- **백엔드 모델**: Upstage `solar-pro4` (`backend/services/tone_converter.py`)
- **공통 입력 원문 (`text`)**:
  > `"내일 오후 회의 자료 아직 덜 만들었는데 내일 오전까지 보내드릴게요."`

---

## 1. 테스트 요약

| # | `target_audience` | 수신 대상 | HTTP 상태 코드 | 결과 | 스크린샷 |
| :-: | :--- | :--- | :---: | :---: | :--- |
| 1 | `boss` | 상사 / 임원 | `200 OK` | PASS | [post_convert_boss-2026-12-04T08-46-08-261Z.png](./post_convert_boss-2026-12-04T08-46-08-261Z.png) |
| 2 | `colleague` | 타팀 동료 | `200 OK` | PASS | [post_convert_colleague-2026-12-04T08-47-03-358Z.png](./post_convert_colleague-2026-12-04T08-47-03-358Z.png) |
| 3 | `client` | 고객 / 외부 | `200 OK` | PASS | [post_convert_client-2026-12-04T08-47-36-274Z.png](./post_convert_client-2026-12-04T08-47-36-274Z.png) |
| 4 | `team` | 팀 내 동료 | `200 OK` | PASS | [post_convert_team-2026-12-04T08-47-58-247Z.png](./post_convert_team-2026-12-04T08-47-58-247Z.png) |

**전체 결과**: 4 / 4 건 모두 `200 OK` 및 스키마(`converted_text`, `target_audience`, `original_text`) 정상 반환 확인.

---

## 2. `target_audience`별 상세 테스트 결과

### 2-1. `boss` (상사 / 임원)
- **요청 본문**:
  ```json
  {
    "text": "내일 오후 회의 자료 아직 덜 만들었는데 내일 오전까지 보내드릴게요.",
    "target_audience": "boss"
  }
  ```
- **응답 본문 (`200 OK`, `content-length: 270`)**:
  ```json
  {
    "converted_text": "내일 오후 회의 자료는 현재 마무리 작업 중이며, 내일 오전까지 발송드리겠습니다.",
    "target_audience": "boss",
    "original_text": "내일 오후 회의 자료 아직 덜 만들었는데 내일 오전까지 보내드릴게요."
  }
  ```
- **검증 내용**: 간결한 보고형 격식체(`~중이며, ~발송드리겠습니다.`)로 변환됨.

---

### 2-2. `colleague` (타팀 동료)
- **요청 본문**:
  ```json
  {
    "text": "내일 오후 회의 자료 아직 덜 만들었는데 내일 오전까지 보내드릴게요.",
    "target_audience": "colleague"
  }
  ```
- **응답 본문 (`200 OK`, `content-length: 458`)**:
  ```json
  {
    "converted_text": "내일 오전에 예정되어 있는 회의 자료가 현재 마무리 단계에 있습니다. 작성에 다소 시간이 소요되어 죄송하며, 내일 오전 중으로 완성된 자료를 공유드리도록 하겠습니다. 편하신 시간대에 확인해 주시면 감사하겠습니다.",
    "target_audience": "colleague",
    "original_text": "내일 오후 회의 자료 아직 덜 만들었는데 내일 오전까지 보내드릴게요."
  }
  ```
- **검증 내용**: 협업 맥락에서 정중하고 배려 있는 어조(`~죄송하며`, `~공유드리도록 하겠습니다`, `~확인해 주시면 감사하겠습니다`)로 변환됨. (참고: 원문의 "내일 오후 회의 자료"가 "내일 오전에 예정되어 있는 회의 자료"로 일부 변형된 점 관찰됨)

---

### 2-3. `client` (고객 / 외부)
- **요청 본문**:
  ```json
  {
    "text": "내일 오후 회의 자료 아직 덜 만들었는데 내일 오전까지 보내드릴게요.",
    "target_audience": "client"
  }
  ```
- **응답 본문 (`200 OK`, `content-length: 474`)**:
  ```json
  {
    "converted_text": "내일 오후로 예정된 회의 자료 준비가 아직 진행 중입니다. 완성된 자료는 내일 오전 중으로 송부해 드리겠습니다. 마무리 작업에 시간이 조금 더 필요하여 기한을 내일 오전으로 조정하고자 하니 너른 양해 부탁드립니다. 감사드립니다.",
    "target_audience": "client",
    "original_text": "내일 오후 회의 자료 아직 덜 만들었는데 내일 오전까지 보내드릴게요."
  }
  ```
- **검증 내용**: 외부 고객 대상 공식 비즈니스 표현(`송부해 드리겠습니다`, `너른 양해 부탁드립니다`, `감사드립니다`)으로 격식을 갖추어 변환됨.

---

### 2-4. `team` (팀 내 동료)
- **요청 본문**:
  ```json
  {
    "text": "내일 오후 회의 자료 아직 덜 만들었는데 내일 오전까지 보내드릴게요.",
    "target_audience": "team"
  }
  ```
- **응답 본문 (`200 OK`, `content-length: 269`)**:
  ```json
  {
    "converted_text": "내일 오후 회의 자료는 아직 완성되지 않았으나, 내일 오전까지 보내드리겠습니다.",
    "target_audience": "team",
    "original_text": "내일 오후 회의 자료 아직 덜 만들었는데 내일 오전까지 보내드릴게요."
  }
  ```
- **검증 내용**: 군더더기 없이 명확하고 자연스러운 팀 내 존댓말(`~보내드리겠습니다.`)로 변환됨.

---

## 3. 참고 사항
- 첫 시도 당시 샌드박스 환경의 외부 네트워크 차단으로 인해 Upstage API 호출 시 `500 Internal Server Error`가 발생했으며, 외부 네트워크 허용 상태로 FastAPI 서버(`uvicorn --reload`)를 재시작한 뒤 4건 모두 정상(`200 OK`) 통과했습니다.
- 응답 스키마(`ConvertResponse`: `converted_text`, `target_audience`, `original_text`) 및 CORS 헤더(`access-control-allow-origin: *`) 정상 확인했습니다.
