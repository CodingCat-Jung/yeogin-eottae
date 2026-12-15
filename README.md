# 여긴어때 (yeogin-eottae) — AI 맞춤형 여행 플래너

사용자의 여행 취향 설문을 기반으로 **RAG(ChromaDB) + Google Gemini 2.5 Flash**를 활용해 개인화된 여행지와 일자별 코스를 추천하고, **Google Places / Mapbox** 기반 지도·장소·숙소 정보와 저장함(북마크/위시리스트)·여행 이력 관리 기능을 제공하는 풀스택 AI 여행 플래너입니다.

---

## 시스템 아키텍처

```mermaid
flowchart LR
    User["Browser"] --> FE["React SPA + Nginx\n(FE--distribution)"]
    FE -->|"/api/* (Cookie Session + CSRF)"| BE["FastAPI API Server\n(server-sync)"]
    BE --> DB[("MySQL 8.0 / SQLite")]
    BE --> Chroma[("ChromaDB\nRAG Vector Store")]
    BE --> Gemini["Google Gemini 2.5 Flash"]
    BE --> Places["Google Places / Mapbox API"]
```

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

## 주요 환경변수

### 백엔드 (`server-sync` 브랜치 `.env.example`)
| 변수명 | 설명 | 비고 |
| :--- | :--- | :--- |
| `SESSION_SECRET` | Starlette 세션 쿠키 서명 키 | **필수** (32자 이상 무작위 문자열) |
| `APP_ENV` | 실행 환경 (`dev` / `prod`) | `prod` 시 `/docs`·`debug_prompt` 비활성화 |
| `SESSION_HTTPS_ONLY` / `SESSION_SAMESITE` | 세션·CSRF 쿠키 보안 속성 | 운영 HTTPS 환경에서 `true` / `lax` 권장 |
| `FRONT_ORIGINS` | CORS 허용 오리진 목록 (콤마 구분) | 예: `https://your-frontend.example.com` |
| `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `MYSQL_ROOT_PASSWORD` | MySQL 8.0 접속 및 컨테이너 설정 | Docker Compose 시 필수 |
| `GOOGLE_API_KEY` | Gemini API 키 | `x-goog-api-key` 헤더로 전송 |
| `GOOGLE_PLACES_API_KEY` / `MAPBOX_TOKEN` | 장소 정보 및 지오코딩 보강 API 키 | 선택/권장 |

### 프론트엔드 (`FE--distribution` 브랜치 `.env.example`)
| 변수명 | 설명 | 비고 |
| :--- | :--- | :--- |
| `VITE_MAPBOX_TOKEN` | Mapbox GL JS 공개 토큰 | 도메인 제한 설정 권장 |
| `VITE_BACKEND_ADDRESS` | 백엔드 API URL | Nginx `/api/` 프록시 사용 시 빈 문자열 가능 |

---

## 실행 방법

### 1. 백엔드 (`server-sync`)
```bash
git checkout server-sync
cp .env.example .env
# .env에 필수 환경변수 입력 후 실행
docker compose up --build -d
```
- 로컬 실행: `pip install -r requirements.txt` 후 `uvicorn app.main:api --host 0.0.0.0 --port 8000`

### 2. 프론트엔드 (`FE--distribution`)
```bash
git checkout FE--distribution
cp .env.example .env
npm ci
npm run dev
```
- Docker/Nginx 배포 시 `nginx.conf`의 `/api/` 업스트림(`http://api:8000`)을 백엔드 컨테이너/서비스 주소에 맞게 연결합니다.

---

## 보안 강화 내역
- **자격 증명·로그 보호**: 평문 비밀번호·세션 쿠키 디버그 로그 제거, `SESSION_SECRET` 하드코딩 폴백 제거, `c.txt`·`test.db`·가상환경·업로드 파일 추적 제거 및 히스토리 정리
- **인증·CSRF·XSS**: 백엔드 비밀번호 최소 8자 정책 강제, `PATCH /api/auth/me` 및 추천 API에 상수시간(`secrets.compare_digest`) CSRF 검증 통일, 프론트 Mapbox 팝업 `.setHTML()` → `.setDOMContent()`/`textContent` 교체(XSS 차단), `re_uri` 리다이렉트 검증
- **인프라·API**: MySQL `3306` 외부 포트 개방 제거, `Dockerfile` 비루트(`appuser`) 및 `.dockerignore` 추가, Gemini API 키 헤더 전송 전환, `APP_ENV=prod` 시 OpenAPI 문서 및 `debug_prompt` 비활성화
