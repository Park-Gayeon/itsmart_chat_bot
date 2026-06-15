FROM python:3.12-slim

WORKDIR /app

# 시스템 패키지
# curl : healthcheck 용도
# build-essential : 일부 pip 패키지 컴파일 필요
RUN apt-get update && apt-get install -y \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 패키지 먼저 설치 (캐시 레이어 활용)
# requirements.txt 변경 없으면 이 레이어는 재빌드 안 함
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 소스코드 복사
COPY . .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]