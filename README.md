# 여긴어때 (yeogin-eottae) — Backend API (`server-sync`)

FastAPI 기반 AI 여행 추천 백엔드 서버입니다. 사용자 설문을 저장하고 **ChromaDB RAG + Google Gemini 2.5 Flash**로 일자별 여행 일정을 생성하며, **Google Places / Mapbox**로 장소·좌표 정보를 보강합니다.

---

## 주요 API 엔드포인트

| Prefix | 모듈 | 주요 기능 |
| :--- | :--- | :--- |
| `/api/auth` | `app/api/v1/endpoints/auth.py` | 회원가입, 쿠키 세션 로그인/로그아웃, `/me` 조회·수정, 아바타 조회, `/csrf` 토큰 발급 |
| `/api/v1/survey` | `app/api/v1/endpoints/survey.py` | 여행 취향 설문 저장 및 RAG/Gemini 기반 일정 추천(`/recommend`) |
| `/api` | `app/api/v1/endpoints/recommendation.py` | 추천 이력 목록·상세 조회 및 사용자 평점 저장 |
| `/api` | `app/api/v1/endpoints/savebox.py` | 여행지 북마크 및 위시리스트 토글·조회 |
| `/api` | `app/api/v1/endpoints/upload.py` | 프로필 아바타 및 이미지 업로드 |
| `/api/v1` | `app/api/v1/endpoints/emergency.py` | 국가별 긴급 연락처 조회 |
| `/health` | `app/main.py` | 서버 헬스체크 |

---

## 환경변수 및 실행 방법

`.env.example`을 복사해 `.env`를 작성하세요.
- **필수**: `SESSION_SECRET`(32자 이상 무작위 문자열), `GOOGLE_API_KEY`, `DB_*`, `MYSQL_ROOT_PASSWORD`, `FRONT_ORIGINS`
- **선택/권장**: `GOOGLE_PLACES_API_KEY`, `MAPBOX_TOKEN`, `APP_ENV=prod`, `SESSION_HTTPS_ONLY=true`

### Docker Compose 실행
```bash
cp .env.example .env
docker compose up --build -d
```

### 로컬 Python 실행
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:api --host 0.0.0.0 --port 8000
```

---

## 보안 구성
- `SESSION_SECRET` 미설정 또는 32자 미만 시 서버 기동을 차단합니다.
- 비밀번호는 8자 이상·72바이트 이하 검증 후 `bcrypt`로 해시 저장합니다.
- 상태 변경 요청에는 `secrets.compare_digest` 기반 CSRF 토큰 검증이 적용됩니다.
- `APP_ENV=prod` 설정 시 `/docs`·`/redoc`·`/openapi.json` 및 `debug_prompt` 반환이 비활성화되며, Docker 컨테이너는 비루트(`appuser`)로 실행됩니다.
