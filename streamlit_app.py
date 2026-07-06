import random
import streamlit as st

st.set_page_config(page_title="English Word Quiz", page_icon="🧠", layout="centered")

st.title("🧠 영어 단어 맞추기")
st.caption("영어 단어가 보이면 한글 뜻을 맞혀 보세요.")

WORDS = [
    ("apple", "사과"),
    ("banana", "바나나"),
    ("computer", "컴퓨터"),
    ("river", "강"),
    ("sun", "태양"),
    ("house", "집"),
    ("book", "책"),
    ("music", "음악"),
    ("school", "학교"),
    ("friend", "친구"),
]

if "quiz_word" not in st.session_state:
    st.session_state.quiz_word = random.choice(WORDS)
    st.session_state.show_result = False

word, answer = st.session_state.quiz_word

st.markdown("<h2 style='text-align: center; font-size: 2.2rem;'>" + word.upper() + "</h2>", unsafe_allow_html=True)

user_answer = st.text_input("한글 뜻을 입력하세요", key="user_answer")

col1, col2 = st.columns([1, 1])
with col1:
    if st.button("정답 확인"):
        if user_answer.strip() == answer:
            st.success("정답입니다! 🎉")
        else:
            st.error(f"아쉽습니다. 정답은 '{answer}'입니다.")
        st.session_state.show_result = True

with col2:
    if st.button("다음 문제"):
        st.session_state.quiz_word = random.choice(WORDS)
        st.session_state.show_result = False
        st.session_state.user_answer = ""

if st.session_state.show_result:
    st.info("다음 문제를 눌러 계속해 보세요.")
