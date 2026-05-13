import logging
from datetime import datetime

import streamlit as st


# =========================
# 학생 정보
# =========================
STUDENT_NAME = "최유진"
STUDENT_ID = "2023204017"


# =========================
# EC2 터미널 로그 설정
# =========================
# EC2 터미널에 로그가 함께 출력되는 모습을 보여주기 위한 설정
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)


def write_terminal_log(action: str, detail: str = "") -> None:
    """
    Streamlit 앱 조작 내용을 EC2 터미널에 출력
    """
    message = f"[Streamlit EC2 Demo] action={action}"

    if detail:
        message += f" | {detail}"

    logging.info(message)
    print(message, flush=True)


# =========================
# Streamlit 기본 설정
# =========================
st.set_page_config(
    page_title="Streamlit EC2 Demo",
    page_icon="☁️",
    layout="centered",
)


# =========================
# 화면 구성
# =========================
write_terminal_log(action="page_loaded")

st.title("☁️ Streamlit EC2 배포 데모")

st.caption("오픈소스프로그래밍 과제용 Streamlit 프론트엔드 앱입니다.")

st.markdown(
    f"""
    ### 제출자 정보

    - **이름:** {STUDENT_NAME}
    - **학번:** {STUDENT_ID}

    이 앱은 AWS Learner Lab의 EC2 환경에서 Streamlit 앱을 실행하고,  
    외부 브라우저에서 EC2 주소로 접속 가능한지 확인하기 위한 간단한 데모 앱입니다.

    아래 입력창과 버튼을 조작하면 EC2 터미널에 로그가 출력됩니다.  
    """
)

st.divider()

st.subheader("간단한 입력 테스트")

name = st.text_input(
    "이름 또는 닉네임을 입력하세요.",
    value=STUDENT_NAME,
    placeholder="예: 최유진",
)

deployment_status = st.selectbox(
    "현재 배포 상태를 선택하세요.",
    [
        "EC2 접속 준비 중",
        "Streamlit 실행 중",
        "브라우저 접속 확인 중",
        "정상 실행 확인 완료",
    ],
)

memo = st.text_area(
    "테스트 메모를 입력하세요.",
    placeholder="예: EC2에서 Streamlit 앱 접속 성공!",
    height=120,
)

clicked = st.button("결과 확인하기", type="primary", use_container_width=True)

if clicked:
    checked_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    write_terminal_log(
        action="button_clicked",
        detail=(
            f"name={name or 'empty'}, "
            f"deployment_status={deployment_status}, "
            f"memo_length={len(memo)}"
        ),
    )

    st.success("Streamlit 앱이 정상적으로 동작하고 있습니다.")

    st.subheader("입력 결과")

    st.write(f"**이름:** {name if name else '입력 없음'}")
    st.write(f"**학번:** {STUDENT_ID}")
    st.write(f"**배포 상태:** {deployment_status}")
    st.write(f"**메모:** {memo if memo else '입력 없음'}")
    st.write(f"**확인 시각:** {checked_at}")

    st.info("EC2 터미널에서 버튼 클릭 로그가 출력되었는지 확인해보세요.")

else:
    st.info("입력 후 버튼을 누르면 결과가 표시됩니다.")

st.divider()

with st.expander("데모 영상 촬영 체크리스트"):
    st.markdown(
        """
        - 브라우저 주소창에 EC2 주소가 보이는지 확인
        - EC2 주소로 접속했을 때 Streamlit 앱이 열리는지 확인
        - 입력창에 값을 입력하고 버튼을 클릭
        - 버튼 클릭 후 화면 결과가 바뀌는지 확인
        - 앱 조작 중 EC2 터미널에 로그가 출력되는지 확인
        - 브라우저 화면과 EC2 터미널 로그를 함께 녹화
        """
    )