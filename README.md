# 여긴어때 (yeogin-eottae) — AI 맞춤형 여행 플래너

사용자의 여행 취향 설문을 기반으로 **RAG(ChromaDB) + Google Gemini 2.5 Flash**를 활용해 개인화된 여행지와 일자별 코스를 추천하고, **Google Places / Mapbox** 기반 지도·장소·숙소 정보와 저장함(북마크/위시리스트)·여행 이력 관리 기능을 제공하는 풀스택 AI 여행 플래너입니다.

---

## 브랜치 구조

이 레포지토리는 프론트엔드·백엔드·배포용 코드가 브랜치별로 관리됩니다.

| 브랜치 | 역할 | 주요 기술 스택 |
| :--- | :--- | :--- |
| **`main`** | 프로젝트 종합 안내 (`README.md`) | — |
| **`server-sync`** *(최신 백엔드)* | FastAPI API 서버, RAG/ChromaDB, Gemini 2.5 Flash, Places/Mapbox 연동, Docker Compose | Python 3.11, FastAPI, SQLAlchemy, MySQL 8.0 / SQLite, ChromaDB, `google-generativeai` |
| **`FE--distribution`** *(최신 프론트엔드)* | React SPA, 설문 플로우, Mapbox 지도·일정 시각화, Nginx 컨테이너 | React 18, TypeScript, Vite, React Router v7, Zustand, TailwindCSS, Mapbox GL JS, Nginx |
| `Server` / `FE` / `deploy-front` | 개발·이전 배포 이력 브랜치 | — |

```bash
# 최신 백엔드 코드 확인
git checkout server-sync

# 최신 프론트엔드 코드 확인
git checkout FE--distribution
```

---

## 주요 기능

- **다단계 여행 취향 설문**: 여행 시기, 기간, 예산, 선호 분위기·활동·동행자 등 조건 입력
- **RAG 기반 AI 일정 추천**: 과거 추천·평가 데이터(ChromaDB)를 검색해 프롬프트에 반영하고, `models/gemini-2.5-flash`로 도시 및 일자별 여행 일정 생성 (`fast` / `balanced` / `max` 프로파일 지원)
- **장소·지도·외부 예약 연동**: Google Places API 및 Mapbox Geocoding으로 좌표·장소 메타데이터 보강, Mapbox GL JS 기반 일자별 경로 시각화 및 외부 숙소/항공권 검색 링크 제공
- **계정 및 개인화 기능**: 쿠키 세션 기반 회원가입/로그인, 프로필/아바타 관리, 추천 이력 상세 조회·평가, 북마크/위시리스트, 국가별 긴급 연락처 조회
- **파인튜닝 데이터셋 파이프라인**: 합성 데이터 및 Gemini 파인튜닝용 JSONL 생성 스크립트 포함(`app/scripts/`)

---

## 실행 방법

### 1. 백엔드 (`server-sync` 브랜치)
```bash
git checkout server-sync
cp .env.example .env
# .env에 SESSION_SECRET(32자 이상), DB_*, MYSQL_ROOT_PASSWORD,
# GOOGLE_API_KEY, GOOGLE_PLACES_API_KEY, MAPBOX_TOKEN, FRONT_ORIGINS 입력

docker compose up --build -d
```
- 로컬 Python 실행 시: `pip install -r requirements.txt` 후 `uvicorn app.main:api --host 0.0.0.0 --port 8000`
- 운영 환경(`APP_ENV=prod`)에서는 Swagger(`/docs`, `/openapi.json`)가 비활성화됩니다.

### 2. 프론트엔드 (`FE--distribution` 브랜치)
```bash
git checkout FE--distribution
cp .env.example .env
# .env에 VITE_MAPBOX_TOKEN, VITE_BACKEND_ADDRESS 설정

npm ci
npm run dev
```
- Docker 빌드 시 `nginx.conf`의 `/api/` 업스트림(`http://api:8000`)을 백엔드 컨테이너/서비스 주소에 맞게 연결합니다.

---

## 보안 참고 사항
- `SESSION_SECRET`은 기본 폴백 없이 32자 이상의 무작위 문자열을 필수로 요구하며, 운영 배포 시 HTTPS 종단과 `SESSION_HTTPS_ONLY=true` 설정을 권장합니다.
- 비밀번호는 `bcrypt`로 해시 저장되며(최소 8자, 최대 72바이트), 모든 변경 요청에는 CSRF 토큰 검증이 적용됩니다.
- `.env`, SQLite DB(`*.db`), 세션 쿠키 파일(`c.txt`), 가상환경(`.venv/`), 업로드 파일(`static/uploads/`)은 `.gitignore` 및 `.dockerignore`로 제외됩니다.
