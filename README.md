# ជីវិតបួនសន្លឹក · Life Four Cuts (KOICA Photo Booth Web App)

캄보디아 학교·학생 및 KOICA / WFK 현장을 위해 제작된 **크메르어·영어 이중언어 인생네컷 포토부스 웹 애플리케이션**입니다.  
별도 앱 설치 없이 모바일·태블릿(iPad)·PC 브라우저에서 WebRTC 카메라로 촬영하고, 20종 크메르어 테마 프레임·필터·스티커로 꾸민 뒤 **QR 코드 다운로드 및 이메일 전송**까지 한 번에 완료할 수 있습니다.

---

## 1. 주요 기능

- **4가지 포토부스 레이아웃 지원**
  - `strip4`: 4컷 세로 스트립 (`1200 × 3600`)
  - `strip3`: 3컷 세로 스트립 (`1200 × 2800`)
  - `grid22`: 2×2 정사각형 격자 (`1200 × 1340`)
  - `grid22v`: 2×2 세로형 격자 (`1200 × 1600`, 3:4 인물 사진 최적화)
- **크메르어·영어 커스텀 프레임 & 테마**
  - 학교·학생·KOICA/WFK 행사에 맞춘 **20종 투명 PNG 프레임 오버레이** (레이아웃별 자동 분류)
  - **커스텀 템플릿 업로드**: 규격 가이드 PNG를 다운로드해 직접 디자인한 투명 PNG 프레임을 즉시 적용 가능
- **모바일·태블릿 최적화 WebRTC 카메라**
  - 전면/후면 카메라 전환, 하드웨어·디지털 줌 슬라이더(`0.5× ~ 3.0×`) 및 핀치 줌
  - 카운트다운 타이머 설정, 개별 컷 재촬영(Retake), iOS Safari 및 모바일 가로/세로 화면 대응
- **HTML5 Canvas 실시간 편집**
  - 색상 필터 및 밝기·채도·대비 미세 보정
  - 드래그·크기 조절·회전이 가능한 스티커 꾸미기 및 날짜 스탬프 자동 배치
- **간편 공유 및 백엔드 연동 (`server.js`)**
  - **청크 분할 업로드**(`/api/upload/chunk`, `/api/upload/complete`) 및 Cloudinary 클라우드 저장(미설정 시 로컬 `uploads/` 자동 폴백)
  - **QR 코드 즉시 생성**: 스마트폰으로 스캔해 `/photo/:id` 전용 다운로드 페이지에서 바로 저장
  - **이메일 사진 전송**(`/api/email`): Nodemailer 기반 첨부파일 발송 (Gmail SMTP 또는 Ethereal 테스트 계정 자동 폴백)

---

## 2. 기술 스택

| 영역 | 기술 |
|---|---|
| **Frontend** | Vanilla HTML5, CSS3, JavaScript (ES6+), WebRTC (`getUserMedia`), HTML5 Canvas, `qrcode-generator` |
| **Backend** | Node.js, Express 5, Multer, Nodemailer, Cloudinary SDK, CORS, dotenv |
| **Deployment / Tunneling** | Render (`/healthcheck` 슬립 방지 엔드포인트), Cloudflare Tunnel / Localtunnel 실행 스크립트 |

---

## 3. 프로젝트 구조

```text
life-four-cuts/
├── index.html          # 5단계 포토부스 UI (시작 → 레이아웃 → 촬영 → 편집 → 결과/공유)
├── style.css           # 반응형·모바일/iPad 최적화 스타일시트
├── app.js              # 카메라 제어, Canvas 프레임 합성, 필터·스티커, 청크 업로드 클라이언트 로직
├── server.js           # Express 5 API 서버 (업로드, Cloudinary, 이메일 발송, 모바일 다운로드 페이지)
├── assets/             # 20종 크메르어·영어 투명 PNG 프레임 오버레이, KOICA/WFK 로고, 규격 가이드
├── package.json        # Node.js 의존성 및 실행 스크립트
└── .env.example        # 환경 변수 설정 예시
```

---

## 4. 설치 및 실행 방법

### ① 의존성 설치
```bash
npm install
```

### ② 환경 변수 설정 (`.env`)
`.env.example`을 참고하여 `.env` 파일을 작성합니다. (미설정 시 로컬 저장 및 Ethereal 테스트 이메일로 자동 동작합니다.)
```env
PORT=3000
CLOUDINARY_URL=cloudinary://<api_key>:<api_secret>@<cloud_name>
EMAIL_USER=your_gmail@gmail.com
EMAIL_PASS=your_app_password
```

### ③ 서버 실행
```bash
npm start
```
브라우저에서 `http://localhost:3000`으로 접속합니다. (모바일 기기에서 카메라를 사용하려면 HTTPS 환경이 필요하므로, 로컬 테스트 시 포함된 Cloudflare Tunnel 스크립트 등을 활용해 HTTPS로 연결할 수 있습니다.)

---

## 5. 주요 API 엔드포인트

| Method | Endpoint | 설명 |
|---|---|---|
| `POST` | `/api/upload` | Base64 완성 이미지 단건 업로드 |
| `POST` | `/api/upload/chunk` | 대용량 이미지 Base64 청크 단위 전송 |
| `POST` | `/api/upload/complete` | 전송된 청크 병합 및 Cloudinary/로컬 저장 후 URL 반환 |
| `POST` | `/api/email` | 완성 사진을 첨부파일로 이메일 전송 |
| `GET` | `/photo/:id` | QR 스캔용 모바일 사진 다운로드 페이지 |
| `GET` | `/healthcheck` | 서버 상태 확인 (Render / UptimeRobot 모니터링용) |
