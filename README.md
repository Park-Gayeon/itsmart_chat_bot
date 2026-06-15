# 🤖 ITSmart ChatBot
### 구현 소스 기반 AI 로 작성된 README 파일입니다.

소스코드 분석 기반 AI 챗봇 플랫폼. FastAPI 백엔드, Streamlit 프론트엔드, Qdrant 벡터 DB, Ollama LLM을 활용한 멀티 컨테이너 애플리케이션입니다.


---

## 📋 목차

- [시스템 아키텍처](#시스템-아키텍처)
- [기술 스택](#기술-스택)
- [프로젝트 구조](#프로젝트-구조)
- [설치 및 실행](#설치-및-실행)
- [포트 및 엔드포인트](#포트-및-엔드포인트)
- [데이터 영속성](#데이터-영속성)
- [개발 가이드](#개발-가이드)

---

## 🏗️ 시스템 아키텍처

```
┌─────────────────────────────────────────────────────────┐
│                   Docker Network (internal)             │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────────┐                                       │
│  │  Streamlit   │  Port: 8501                           │
│  │  (Frontend)  │  ◄─── 사용자 인터페이스                │
│  └──────┬───────┘                                       │
│         │ http://fastapi:8000                           │
│  ┌──────▼───────┐                                       │
│  │   FastAPI    │  Port: 8000                           │
│  │  (Backend)   │  ◄─── REST API                        │
│  └──────┬───────┘                                       │
│         │                                               │
│    ┌────┴──────┬───────────┐                            │
│    │           │           │                            │
│ ┌──▼───┐ ┌─────▼──┐  ┌─────▼────┐                       │
│ │Qdrant│ │ Ollama │  │   Cache  │                       │
│ │ (DB) │ │ (LLM)  │  │ (Models) │                       │
│ └──────┘ └────────┘  └──────────┘                       │
│                                                         │
│  Volumes: qdrant_data, ollama_data, model_cache         │
└─────────────────────────────────────────────────────────┘
```

### 컴포넌트 역할

| 컴포넌트 | 역할 | 포트 |
|---------|------|------|
| **Streamlit** | 웹 UI 제공 | 8501 |
| **FastAPI** | REST API 서버 | 8000 |
| **Qdrant** | 벡터 데이터베이스 | 6333 |
| **Ollama** | LLM 서버 (Qwen, Llama 등) | 11434 |

---

## 🛠️ 기술 스택

### Backend
- **Framework**: FastAPI 0.137.0
- **Server**: Uvicorn 0.49.0
- **Python**: 3.12-slim

### Frontend
- **Framework**: Streamlit 1.58.0
- **HTTP Client**: httpx 0.28.1
- **Python**: 3.12-slim

### Data & AI
- **Vector DB**: Qdrant (최신)
- **LLM**: Ollama (Qwen, Llama 등 모델 지원)
- **Embeddings**: Sentence-Transformers 3.0.1
- **Model Cache**: HuggingFace

### Infrastructure
- **Containerization**: Docker & Docker Compose
- **Orchestration**: Docker Compose
- **Internal Network**: Bridge Network

---

## 📁 프로젝트 구조

```
itsmart_chat_bot/
├── backend/
│   ├── main.py                 # FastAPI 메인 진입점
│   ├── Dockerfile              # Backend 이미지 정의
│   ├── requirements.txt        # Python 의존성
│   ├── embedder/               # 임베딩 모듈
│   │   ├── __init__.py
│   │   └── embedder.py
│   ├── parser/                 # 파일 파싱 모듈
│   │   ├── __init__.py
│   │   ├── file_parser.py
│   │   └── python_parser.py
│   └── rag/                    # RAG 파이프라인
│       ├── __init__.py
│       └── rag.py
│
├── frontend/
│   ├── app.py                  # Streamlit 메인 앱
│   ├── Dockerfile              # Frontend 이미지 정의
│   └── requirements.txt        # Python 의존성
│
├── docker-compose.yml         # 멀티 컨테이너 오케스트레이션
├── .env.example               # 환경 변수 템플릿
├── .gitignore                 # Git 무시 파일
├── README.md                  # 이 문서
└── LICENSE                    # 라이선스
```

---

## 🚀 설치 및 실행

### 1️⃣ 사전 요구사항

- **Docker** & **Docker Compose** 설치
  ```bash
  # Docker 설치 확인
  docker --version
  docker-compose --version
  ```
- **최소 메모리**: 4GB 이상 (Ollama 모델 로드용)
- **디스크 공간**: 20GB 이상 (모델 캐시용)

### 2️⃣ 환경 설정

`.env` 파일 생성:
```bash
cp .env.example .env
```

기본값 (`.env`):
```env
QDRANT_HOST=qdrant
QDRANT_PORT=6333
OLLAMA_HOST=ollama
OLLAMA_PORT=11434
FASTAPI_HOST=fastapi
FASTAPI_PORT=8000
HF_MODEL_NAME=jinaai/jina-embeddings-v2-base-code
```

### 3️⃣ 컨테이너 실행

**전체 스택 시작 (권장):**
```bash
docker-compose up --build
```

**백그라운드 실행:**
```bash
docker-compose up -d --build
```

**특정 서비스만 실행:**
```bash
docker-compose up fastapi streamlit -d
```

### 4️⃣ 컨테이너 상태 확인

```bash
# 실행 중인 컨테이너 확인
docker-compose ps

# 전체 로그 확인
docker-compose logs -f

# 특정 서비스 로그
docker-compose logs -f fastapi
docker-compose logs -f streamlit
docker-compose logs -f qdrant
docker-compose logs -f ollama
```

**예상 출력:**
```
chatbot-qdrant      Up X seconds (healthy)   0.0.0.0:6333->6333/tcp
chatbot-ollama      Up X seconds             0.0.0.0:11434->11434/tcp
chatbot-backend     Up X seconds (healthy)   0.0.0.0:8000->8000/tcp
chatbot-frontend    Up X seconds             0.0.0.0:8501->8501/tcp
```

### 5️⃣ 컨테이너 중지 및 정리

```bash
# 컨테이너 중지 (데이터 유지)
docker-compose down

# 볼륨 제거 (데이터 삭제)
docker-compose down -v

# 이미지도 함께 제거
docker-compose down -v --rmi all
```

---

## 🌐 포트 및 엔드포인트

### 외부 접속 (호스트에서)

| 서비스 | URL | 용도 |
|--------|-----|------|
| **Streamlit** | http://localhost:8501 | 웹 UI |
| **FastAPI** | http://localhost:8000 | REST API |
| **FastAPI Docs** | http://localhost:8000/docs | Swagger UI |
| **FastAPI ReDoc** | http://localhost:8000/redoc | ReDoc 문서 |
| **Qdrant Dashboard** | http://localhost:6333/dashboard | 벡터 DB 관리 |
| **Ollama API** | http://localhost:11434 | LLM API |

### 내부 통신 (컨테이너 간)

| 서비스 | 내부 주소 | 포트 |
|--------|---------|------|
| FastAPI | http://fastapi:8000 | 8000 |
| Qdrant | http://qdrant:6333 | 6333 |
| Ollama | http://ollama:11434 | 11434 |

### FastAPI 엔드포인트

```
GET  /              - 루트 (Hello World)
GET  /health        - 헬스체크
GET  /docs          - Swagger UI
GET  /redoc         - ReDoc 문서
```

---

## 💾 데이터 영속성

### Named Volumes

| Volume | 마운트 경로 | 용도 | 크기 | 필수 |
|--------|-----------|------|------|------|
| `qdrant_data` | `/qdrant/storage` | 벡터 DB 데이터 | 가변 | ✅ |
| `ollama_data` | `/root/.ollama` | LLM 모델 저장 | 5~10GB | ✅ |
| `model_cache` | `/root/.cache/huggingface` | 임베딩 모델 캐시 | 100MB~500MB | ✅ |
| `upload_data` | `/app/uploads` | 업로드 파일 | 가변 | ✅ |

### 데이터 확인

```bash
# 전체 볼륨 목록
docker volume ls

# 특정 볼륨 상세 정보
docker volume inspect itsmart_chat_bot_qdrant_data

# 볼륨 사용량 확인
docker system df
```

### 데이터 백업

```bash
# Qdrant 벡터 DB 백업
docker run --rm -v itsmart_chat_bot_qdrant_data:/data \
  -v $(pwd):/backup alpine tar czf /backup/qdrant.tar.gz /data

# 복원
docker run --rm -v itsmart_chat_bot_qdrant_data:/data \
  -v $(pwd):/backup alpine tar xzf /backup/qdrant.tar.gz -C /
```

---

## 👨‍💻 개발 가이드

### 컨테이너 시작 순서

```
1️⃣ Qdrant 시작
   └─ healthcheck 대기 (시작: ~5-10초)
        │
2️⃣ Ollama 시작 (병렬)
   └─ 즉시 시작
        │
3️⃣ FastAPI 시작
   ├─ Qdrant.healthy 대기
   └─ Ollama.started 대기
   └─ healthcheck 대기 (시작: ~15-180초, 모델 다운로드 시간)
        │
4️⃣ Streamlit 시작
   └─ FastAPI.healthy 대기
   └─ 즉시 접속 가능
```

### 코드 수정 및 재빌드

**Backend 수정 후:**
```bash
docker-compose up -d --build fastapi
docker-compose logs -f fastapi
```

**Frontend 수정 후:**
```bash
docker-compose up -d --build streamlit
docker-compose logs -f streamlit
```

**의존성 추가 후 (requirements.txt):**
```bash
docker-compose down
docker-compose up --build
```

### 컨테이너 내부 접근

**FastAPI 쉘 접근:**
```bash
docker exec -it chatbot-backend /bin/bash
```

**Streamlit 쉘 접근:**
```bash
docker exec -it chatbot-frontend /bin/bash
```

**컨테이너 간 통신 테스트:**
```bash
# FastAPI에서 Qdrant 연결 확인
docker exec chatbot-backend curl http://qdrant:6333/health

# FastAPI에서 Ollama 연결 확인
docker exec chatbot-backend curl http://ollama:11434/api/tags
```

### 디버깅

**실시간 로그 확인:**
```bash
# 모든 서비스 로그
docker-compose logs --follow

# 타임스탬프 포함
docker-compose logs --follow --timestamps

# 특정 서비스 마지막 50줄
docker-compose logs --tail=50 fastapi
```

**리소스 모니터링:**
```bash
# 실시간 CPU, 메모리 사용량
docker stats

# 한 번 출력
docker stats --no-stream
```

---

## 📊 컨테이너 헬스체크

### Healthcheck 설정

| 서비스 | 엔드포인트 | interval | timeout | start_period |
|--------|-----------|----------|---------|--------------|
| **Qdrant** | `/health` | 10s | 5s | 기본값 |
| **FastAPI** | `/health` | 10s | 5s | 180s |

### 헬스 상태 확인

```bash
# 컨테이너 상태 확인
docker-compose ps

# 상세 헬스 정보
docker inspect --format='{{.State.Health.Status}}' chatbot-backend
docker inspect --format='{{.State.Health}}' chatbot-backend
```

---

## 🔧 문제 해결

### 1. 컨테이너가 시작되지 않음

**증상:** `docker-compose up` 실행 후 즉시 종료됨

**해결:**
```bash
# 로그 확인
docker-compose logs

# 개별 서비스 로그
docker-compose logs qdrant
docker-compose logs fastapi

# 재빌드
docker-compose down
docker-compose up --build
```

### 2. Qdrant Healthcheck 실패 (unhealthy)

**증상:** `qdrant` 컨테이너가 `unhealthy` 상태로 유지

**해결:**
```bash
# Qdrant 로그 확인
docker-compose logs qdrant

# 포트 사용 중인지 확인
lsof -i :6333

# 볼륨 권한 확인
docker volume inspect itsmart_chat_bot_qdrant_data

# 수동 healthcheck 테스트
docker exec chatbot-qdrant wget -q -O- http://localhost:6333/health
```

### 3. FastAPI 연결 불가

**증상:** `Connection refused` 또는 `Connection timeout`

**해결:**
```bash
# 서비스 상태 확인
docker-compose ps fastapi

# FastAPI 로그 확인
docker-compose logs fastapi

# 포트 바인딩 확인
docker port chatbot-backend

# 직접 접속 테스트
curl http://localhost:8000/health
```

### 4. Streamlit이 계속 재시작됨

**증상:** Streamlit 컨테이너가 반복적으로 재시작

**해결:**
```bash
# 상세 로그 확인
docker-compose logs streamlit

# 에러 메시지 확인
docker-compose logs --tail=100 streamlit

# 환경 변수 확인
docker-compose config | grep -A 10 streamlit
```

### 5. 모든 컨테이너가 함께 종료됨

**원인:** 한 서비스 실패 → `depends_on` 대기 → 체인 실패

**해결:**
```bash
# 각 서비스를 단계적으로 시작
docker-compose up -d qdrant
docker-compose logs -f qdrant
# qdrant가 healthy가 될 때까지 대기

docker-compose up -d ollama fastapi
docker-compose logs -f fastapi
# fastapi가 healthy가 될 때까지 대기

docker-compose up -d streamlit
docker-compose logs -f streamlit
```

### 6. 메모리 부족 에러

**증상:** `OOMKilled` 또는 메모리 부족 에러

**해결:**
```bash
# Docker 메모리 설정 증가 (Docker Desktop)
# Settings → Resources → Memory: 최소 4GB

# 불필요한 컨테이너/이미지 정리
docker system prune -a

# 메모리 사용량 확인
docker stats
```

---

## 📈 성능 최적화

### 모델 캐싱

**첫 실행 시** 모델이 다운로드됩니다:
- **Jina Embeddings**: ~100MB
- **Ollama 모델**: 설정에 따라 500MB~10GB

**캐시 활용:**
```bash
# 모델 캐시 확인
docker volume inspect itsmart_chat_bot_model_cache

# 캐시 재사용을 위해 docker-compose down 사용 권장
# docker-compose down -v 사용하면 캐시 삭제됨!
```

### 이미지 최적화

**현재 기본 이미지:**
- Python 3.12-slim (경량)
- 멀티스테이지 빌드 미적용

**추후 최적화:**
```dockerfile
# 멀티스테이지 빌드 예시
FROM python:3.12-slim as builder
RUN pip install --user -r requirements.txt

FROM python:3.12-slim
COPY --from=builder /root/.local /root/.local
```

---

## 🚀 배포 가이드

### 프로덕션 체크리스트

- [ ] 포트 노출 제한 (내부 통신만, 외부 방화벽 설정)
- [ ] 환경 변수 보안 (.env 파일 관리)
- [ ] 볼륨 백업 전략 수립
- [ ] 로그 집계 (ELK, Datadog 등)
- [ ] 모니터링 설정 (Prometheus, Grafana)
- [ ] HTTPS 적용 (Nginx, Let's Encrypt)
- [ ] 리소스 제한 설정 (CPU, Memory)

### 프로덕션 docker-compose.yml 예시

```yaml
# environment에서 민감한 정보 제거
# healthcheck start_period 증가
# 리소스 제한 추가
# restart policy 조정
```

---

## 📚 추가 자료

- [Docker 공식 문서](https://docs.docker.com/)
- [Docker Compose 문서](https://docs.docker.com/compose/)
- [FastAPI 공식 문서](https://fastapi.tiangolo.com/)
- [Streamlit 공식 문서](https://docs.streamlit.io/)
- [Qdrant 공식 문서](https://qdrant.tech/documentation/)
- [Ollama GitHub](https://github.com/ollama/ollama)

---

## 📝 라이선스

MIT License - 자유롭게 사용, 수정, 배포 가능

---

## 📞 지원 및 문의

문제 발생 시:

1. **로그 확인:**
   ```bash
   docker-compose logs -f
   ```

2. **포트 확인:**
   ```bash
   lsof -i :8501
   lsof -i :8000
   lsof -i :6333
   lsof -i :11434
   ```

3. **네트워크 테스트:**
   ```bash
   docker exec -it chatbot-backend curl http://qdrant:6333/health
   ```

4. **볼륨 확인:**
   ```bash
   docker volume ls
   docker volume inspect itsmart_chat_bot_qdrant_data
   ```

---

**마지막 업데이트:** 2026-06-15  
**프로젝트 버전:** 0.1.0  
**상태:** 개발 진행 중 (Hello World 단계)
