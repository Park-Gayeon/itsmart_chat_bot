import streamlit as st
import httpx
import os

st.set_page_config(
    page_title="ITSmart Chatbot",
    page_icon="🤖",
    layout="wide"
)

FASTAPI_HOST = os.getenv("FASTAPI_HOST", "fastapi")
FASTAPI_PORT = os.getenv("FASTAPI_PORT", "8000")
API_BASE_URL = f"http://{FASTAPI_HOST}:{FASTAPI_PORT}"


def check_api_health():
    """Backend 헬스체크"""
    try:
        response = httpx.get(f"{API_BASE_URL}/health", timeout=3)
        return response.status_code == 200
    except Exception:
        return False


# 헤더
st.markdown("<h1 style='color: #1f77b4;'>🤖 ITSmart Chatbot</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #666;'>소스코드 기반 AI 챗봇</p>", unsafe_allow_html=True)

# Backend 상태 확인
api_healthy = check_api_health()

if api_healthy:
    st.success("✅ Backend API 연결됨")
else:
    st.warning("⚠️ Backend API 연결 불가 (개발 모드)")

# 간단한 테스트 섹션
st.divider()
st.subheader("💬 Hello World Test")
st.write("Backend API에 정상적으로 연결되었을 때 아래 정보를 표시합니다:")

col1, col2 = st.columns(2)

with col1:
    st.write(f"**API Host:** `{FASTAPI_HOST}`")
    st.write(f"**API Port:** `{FASTAPI_PORT}`")

with col2:
    st.write(f"**API Status:** {'✅ Online' if api_healthy else '❌ Offline'}")
    st.write(f"**Base URL:** `{API_BASE_URL}`")

st.divider()

if api_healthy:
    st.info("✨ Frontend & Backend 모두 정상 실행 중!")
else:
    st.info("ℹ️ Frontend는 정상 실행 중입니다. Backend 시작을 기다리는 중입니다.")
