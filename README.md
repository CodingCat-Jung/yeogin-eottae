# 여긴어때 (yeogin-eottae) — Frontend (`FE--distribution`)

React 18 + Vite + React Router DOM v7 기반의 AI 여행 플래너 프론트엔드 SPA입니다. 다단계 여행 취향 설문, Mapbox GL JS 기반 일자별 경로 시각화, 추천 이력·북마크·위시리스트·프로필 관리 UI를 제공합니다.

---

## 기술 스택

- **Core**: React 18.2, TypeScript 5.2, Vite 5.4, React Router DOM v7
- **State & UI**: Zustand 5, TailwindCSS 3, Radix UI / shadcn/ui, Framer Motion, Lucide Icons
- **Map**: Mapbox GL JS 3.15
- **Deploy**: Node 20 Alpine (build) + Nginx 1.27 Alpine (serve & `/api/` reverse proxy)

---

## 환경변수 (`.env.example`)

| 변수명 | 설명 | 비고 |
| :--- | :--- | :--- |
| `VITE_MAPBOX_TOKEN` | Mapbox GL JS 공개 토큰 | 도메인 제한 설정 권장 |
| `VITE_BACKEND_ADDRESS` | 백엔드 API URL | Nginx `/api/` 프록시 사용 시 빈 문자열 가능 |

---

## 실행 및 빌드

### 로컬 개발 서버
```bash
cp .env.example .env
npm ci
npm run dev
```

### 프로덕션 빌드 / Docker 실행
```bash
npm run build

# Docker 컨테이너 빌드 및 실행
docker build --build-arg VITE_BACKEND_ADDRESS="" -t yeogin-eottae-fe .
docker run -p 8080:8080 yeogin-eottae-fe
```
- `nginx.conf`의 `location /api/` 업스트림(`http://api:8000`)을 실제 백엔드 서비스 주소에 맞게 연결해 주세요.

---

## 주요 화면 구성
- **설문 플로우**: `/month`, `/step-time`, `/step2` ~ `/step5`
- **추천 결과 및 지도**: `/result` (일자별 일정 카드, Mapbox 경로·마커, 숙소/항공권 외부 링크, 평점·저장)
- **계정 및 보관함**: `/login`, `/signup`, `/mypage`, `/profile`, `/history`, `/wishlist`

## 보안 참고 사항
- Mapbox 마커 팝업은 `.setDOMContent()` + `textContent`로 렌더링하여 XSS를 차단합니다.
- 로그인·회원가입 후 리다이렉트 파라미터(`re_uri`)는 내부 상대 경로(`/`)만 허용합니다.
- 쿠키 세션 변경 요청 시 `/api/auth/csrf`에서 발급받은 토큰을 `X-CSRF-Token` 헤더로 전송합니다.
