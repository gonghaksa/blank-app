import streamlit as st

st.set_page_config(page_title="Streamlit Elements Demo", page_icon="✨", layout="wide")

st.title("🎈 Streamlit 요소 데모")
st.caption("이 페이지는 텍스트, 입력, 선택, 레이아웃, 상태 메시지를 한 번에 보여줍니다.")

with st.sidebar:
    st.header("사이드바")
    st.checkbox("사이드바 체크박스", value=True)
    st.selectbox("테마 선택", ["Light", "Dark", "System"])

st.success("앱이 정상적으로 실행되고 있습니다.")

left_col, right_col = st.columns(2)

with left_col:
    st.subheader("텍스트와 마크다운")
    st.markdown("- 볼드 텍스트를 사용할 수 있습니다.")
    st.markdown("- 링크도 넣을 수 있습니다: [Streamlit Docs](https://docs.streamlit.io/)")
    st.code("print('Hello, Streamlit!')", language="python")

with right_col:
    st.subheader("상태 메시지")
    st.info("정보 메시지입니다.")
    st.warning("주의가 필요한 내용입니다.")
    st.error("오류 메시지 예시입니다.")

st.divider()

with st.expander("입력 요소 보기"):
    name = st.text_input("이름", placeholder="홍길동")
    age = st.slider("나이", 0, 100, 30)
    preference = st.radio("선호 방식", ["빠르게", "안전하게", "유연하게"], horizontal=True)
    interests = st.multiselect("관심사", ["AI", "데이터", "웹앱", "자동화"])

    if st.button("인사 보내기"):
        st.balloons()
        st.write(f"{name or '익명'}님, {age}세로 선택해 주셔서 감사합니다.")
        st.write(f"선호 방식: {preference}")
        st.write(f"관심사: {', '.join(interests) if interests else '없음'}")

st.divider()

st.subheader("데이터 표시")
metric_col1, metric_col2, metric_col3 = st.columns(3)
metric_col1.metric("방문자", "1,230", "+5%")
metric_col2.metric("활성 사용자", "312", "+12%")
metric_col3.metric("응답 속도", "220ms", "-8%")

st.progress(0.72)

st.json({"framework": "Streamlit", "version": "1.58+", "features": ["widgets", "charts", "forms"]})
