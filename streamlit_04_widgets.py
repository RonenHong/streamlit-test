import streamlit as st

st.title("입력 위젯")

name = st.text_input("이름")
age = st.number_input("나이", min_value=0, step=1)
city = st.selectbox("도시", ["서울", "부산", "대전"])
grade = st.radio("등급", ["basic", "gold"], horizontal=True)
agree = st.checkbox("개인정보 수집에 동의합니다")
score = st.slider("만족도", 1, 5, 3)

if st.button("입력 확인"):
    if not name:
        st.warning("이름을 입력하세요.")
    elif not agree:
        st.warning("동의 항목을 확인하세요.")
    else:
        st.write(f"{name}님, {age}세, {city}, {grade}, 만족도 {score}점")
