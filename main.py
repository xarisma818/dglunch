import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭 제목과 레이아웃 설정)
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="🍱",
    layout="centered",
)

# 2. 앱 제목과 날짜 안내 출력
st.title("🍱 두근두근 급식실")
st.subheader("12월 21일(월) 점심 메뉴")
st.caption("오늘 먹고 싶은 메뉴의 하트 버튼을 눌러 응원해 보세요!")

# 3. 오늘의 급식 메뉴 목록 정의
menu_items = [
    "추가밥",
    "영양닭죽",
    "돈육메추리알조림",
    "오징어초무침",
    "동치미",
    "군고구마",
    "흰우유",
]

# 4. 하트 수를 저장할 세션 상태(session_state) 초기화
# Streamlit은 버튼을 누를 때마다 코드가 위에서부터 다시 실행되므로,
# 값이 초기화되지 않도록 st.session_state에 저장합니다.
if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {menu: 0 for menu in menu_items}

st.divider()

# 5. 메뉴를 한 줄씩 보여 주고, 옆에 하트 버튼 배치
for index, menu in enumerate(menu_items):
    # 왼쪽 열(비율 3)에는 메뉴 이름, 오른쪽 열(비율 1)에는 하트 버튼 배치
    col_menu, col_button = st.columns([3, 1], vertical_alignment="center")

    with col_menu:
        # 메뉴 이름을 글자로 한 줄씩 표시
        st.markdown(f"**{menu}**")

    with col_button:
        # 현재 메뉴의 하트 수 가져오기
        current_hearts = st.session_state.heart_counts[menu]

        # 버튼에 하트 수가 보이도록 라벨 작성
        # key는 각 버튼마다 고유해야 하므로 index를 활용해 구분합니다.
        button_label = f"❤️ {current_hearts}"
        if st.button(button_label, key=f"heart_btn_{index}", use_container_width=True):
            # 버튼을 누르면 해당 메뉴의 하트 수를 1 증가시키고 화면 갱신
            st.session_state.heart_counts[menu] += 1
            st.rerun()
