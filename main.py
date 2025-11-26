# app.py 파일
import streamlit as st

# 페이지 설정
st.set_page_config(page_title="가분수 ➡️ 대분수 변환기", layout="wide")

# 제목과 설명
st.title("🍎 가분수를 대분수로! 🍰")
st.header("✨ 3학년 수학 실력 키우기 ✨")
st.write("분모보다 분자가 더 큰 **가분수**를 입력하면 **대분수**로 고쳐줄게요!")

# 사용자 입력 받기
st.subheader("1단계: 가분수를 입력해 주세요")

# 분모와 분자를 입력받는 칸
numerator = st.number_input("분자 (위에 있는 수):", min_value=1, value=7, step=1)
denominator = st.number_input("분모 (아래에 있는 수):", min_value=1, value=3, step=1)

# 분모는 0이 될 수 없어요!
if denominator == 0:
    st.error("❌ 분모는 0이 될 수 없어요! 다시 입력해 주세요.")
# 가분수가 아닐 때 (분자가 분모보다 작거나 같을 때)
elif numerator < denominator:
    st.warning(f"🤔 {numerator}/{denominator} 는 진분수이거나 1이에요. 가분수를 입력해 주세요.")
elif numerator == denominator:
    st.success(f"🎉 {numerator}/{denominator} 는 1이에요!")
else:
    # 2단계: 변환 과정 보여주기
    st.subheader("2단계: 대분수로 바꾸는 과정")

    # 계산
    whole_number = numerator // denominator  # 몫 (자연수 부분)
    new_numerator = numerator % denominator  # 나머지 (새로운 분자)

    # 과정 설명
    st.markdown(f"**가분수:** $\\frac{{{numerator}}}{{{denominator}}}$")
    st.markdown(f"**1. 분자를 분모로 나눠요:** {numerator} $\\div$ {denominator} = **{whole_number}** (몫) ... **{new_numerator}** (나머지)")
    st.markdown(f"**2. 몫은 자연수 부분**이 되고, **나머지는 새로운 분자**가 돼요.")

    # 3단계: 결과 보여주기
    st.subheader("3단계: 대분수로 변신! ✨")
    
    # 결과를 예쁘게 보여주기 (LaTex 문법 사용)
    st.balloons()
    st.success(f"$$\\frac{{{numerator}}}{{{denominator}}} = {whole_number}\\frac{{{new_numerator}}}{{{denominator}}}$$")
    st.write(f"**정답:** {whole_number} 과 $\\frac{{{new_numerator}}}{{{denominator}}}$ (읽을 때는 **{whole_number}** 와 **{denominator}** 분의 **{new_numerator}** 라고 읽어요!)")

# 하단 팁
st.sidebar.markdown("---")
st.sidebar.markdown("👨‍🏫 **선생님 팁:**")
st.sidebar.markdown("* 가분수는 $\\frac{분자}{분모}$ 에서 분자가 분모보다 크거나 같은 분수예요.")
st.sidebar.markdown("* 대분수는 **자연수**와 **진분수**가 함께 있는 분수예요.")
