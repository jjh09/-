import streamlit as st

st.set_page_config(page_title="우울감 자가진단 챗봇", page_icon="💬", layout="centered")

st.title("💬 우울감 자가진단 챗봇 (CES-D 간단 버전)")
st.markdown("지난 **1주일** 동안의 기분을 기준으로 대화형으로 자가진단을 해보세요.")
st.markdown("※ 이 테스트는 **학교 수행평가용 시뮬레이션**으로, 실제 의료 진단이 아닙니다.")

# 질문 리스트
questions = [
    "기분이 우울했나요?",
    "평소 하던 일에 흥미를 느끼지 못했나요?",
    "잠을 잘 이루지 못했거나 너무 많이 잤나요?",
    "식욕이 줄었거나 늘었나요?",
    "피곤하거나 기운이 없다고 느꼈나요?",
    "자신이 쓸모없다고 느낀 적이 있나요?",
    "집중하기 어려웠나요?",
    "슬프거나 울고 싶었던 적이 있나요?",
    "사람 만나기가 싫었나요?",
    "미래에 대한 희망이 없다고 느꼈나요?"
]

# 세션 상태 초기화
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.score = 0

# 안내 사이드바
st.sidebar.header("사용 안내")
st.sidebar.write("""
- 응답 기준: **0: 거의 없음 | 1: 가끔 | 2: 자주 | 3: 대부분**
- 이 앱은 교육용입니다. 결과는 의학적 진단이 아닙니다.
- 고위험(자살 생각 등)이 의심되면 즉시 보호자나 상담센터에 연락하세요.
""")

# 단계별 대화
if st.session_state.step < len(questions):
    q = questions[st.session_state.step]
    st.subheader(f"Q{st.session_state.step + 1}. {q}")
    st.write("0: 거의 없음 | 1: 가끔 | 2: 자주 | 3: 대부분")

    choice = st.radio("당신의 응답을 선택하세요:", [0, 1, 2, 3], key=f"q{st.session_state.step}")

    if st.button("다음 질문"):
        st.session_state.score += choice
        st.session_state.step += 1
        st.experimental_rerun()

# 모든 질문 완료 후 결과
else:
    total = st.session_state.score
    st.success(f"진단이 완료되었습니다. 총점은 **{total}점** 입니다.")

    if total < 10:
        result = "우울감이 거의 없습니다."
        color = "🟢"
    elif total < 20:
        result = "약한 우울 경향이 있습니다. 스트레스 관리가 필요합니다."
        color = "🟡"
    elif total < 30:
        result = "중등도 우울 경향이 있습니다. 상담을 권장합니다."
        color = "🟠"
    else:
        result = "높은 우울 경향이 있습니다. 전문가 상담이 꼭 필요합니다."
        color = "🔴"

    st.markdown(f"### {color} {result}")

    st.info("※ 본 결과는 의료적 진단이 아니며, 심리상담센터나 정신건강의학과의 도움을 받는 것을 권장합니다.")

    if st.button("다시 하기"):
        st.session_state.step = 0
        st.session_state.score = 0
        st.experimental_rerun()
