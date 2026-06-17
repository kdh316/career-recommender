import streamlit as st
import requests

st.set_page_config(
    page_title="AI·데이터사이언스 진로 추천 앱",
    page_icon="🎯",
    layout="centered"
)

st.title("🎯 AI · 데이터사이언스 진로 추천 앱")

if "result" not in st.session_state:
    st.session_state.result = None

if st.session_state.result is None:

    st.write("관심 분야, 선호 업무, 관심 역량을 선택하면 적합한 진로를 추천합니다.")
    st.divider()

    interest = st.selectbox(
        "관심 분야",
        ["AI", "데이터분석", "웹개발", "클라우드", "반도체"]
    )

    work_type = st.selectbox(
        "선호 업무",
        ["분석", "개발", "연구"]
    )

    skill_interest = st.selectbox(
        "관심 역량",
        ["수학", "프로그래밍", "통계", "전자공학"]
    )

    if st.button("진로 추천받기"):

        data = {
            "interest": interest,
            "work_type": work_type,
            "skill_interest": skill_interest
        }

        try:
            response = requests.post(
                "http://127.0.0.1:8000/recommend",
                json=data
            )

            if response.status_code == 200:
                st.session_state.result = response.json()
                st.rerun()
            else:
                st.error("추천 결과를 받아오지 못했습니다.")

        except requests.exceptions.ConnectionError:
            st.error("FastAPI 서버에 연결할 수 없습니다. 백엔드 서버가 실행 중인지 확인하세요.")

else:

    result = st.session_state.result

    st.markdown("<br><br>", unsafe_allow_html=True)

    st.subheader("추천 진로")
    st.write(result["career"])

    st.subheader("추천 이유")
    st.write(result["reason"])

    st.subheader("필요 역량")
    st.write(result["skills"])

    st.subheader("추천 학습 로드맵")
    st.write(result["roadmap"])

    if st.button("다시 추천받기"):
        st.session_state.result = None
        st.rerun()