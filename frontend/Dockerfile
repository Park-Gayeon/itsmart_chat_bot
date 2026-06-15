FROM python:3.12-slim

WORKDIR /app

# curl : healthcheck 및 내부 통신 확인용
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

# 서버 실행 시 외부 접속 허용 설정
# server.address=0.0.0.0 : 컨테이너 외부에서 접속 가능
# server.headless=true   : 브라우저 자동실행 방지
CMD ["streamlit", "run", "app.py", \
    "--server.port=8501", \
    "--server.address=0.0.0.0", \
    "--server.headless=true"]