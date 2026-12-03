import streamlit as st

# 1. 웹페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 화면 맨 위 제목과 날짜 안내
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("맛있어 보이는 메뉴 옆의 하트 버튼을 눌러 투표해 주세요!")

st.divider()  # 화면 구분선 추가

# 3. 오늘의 급식 메뉴 리스트
menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 4. 하트(좋아요) 개수를 저장할 공간 만들기
# 스트림릿은 버튼을 누를 때마다 코드를 처음부터 다시 실행합니다.
# 숫자가 초기화되지 않고 계속 누적되도록 'session_state'라는 기억 공간을 사용합니다.
if "likes" not in st.session_state:
    # 처음 접속했을 때 모든 메뉴의 하트 수를 0으로 초기화합니다.
    st.session_state.likes = {menu: 0 for menu in menu_list}

# 5. 메뉴를 한 줄씩 화면에 보여주기
for menu in menu_list:
    # 한 줄을 왼쪽(메뉴 이름)과 오른쪽(하트 버튼) 두 칸으로 나눕니다. (비율 3 : 1)
    col1, col2 = st.columns([3, 1])

    with col1:
        # 왼쪽 칸: 메뉴 이름을 글자로 출력 (가독성을 위해 살짝 크게 표시)
        st.markdown(f"#### 🍽️ {menu}")

    with col2:
        # 오른쪽 칸: 현재 이 메뉴가 받은 하트 수 가져오기
        current_likes = st.session_state.likes[menu]

        # 하트 버튼 만들기 (버튼 글자에 현재 하트 수가 함께 표시됩니다)
        # key는 각 버튼을 구별하기 위한 고유 이름표입니다.
        if st.button(f"❤️ {current_likes}", key=f"btn_{menu}", use_container_width=True):
            # 버튼을 클릭하면 해당 메뉴의 하트 수를 1 증가시킵니다.
            st.session_state.likes[menu] += 1
            # 바뀐 하트 숫자가 버튼에 즉시 반영되도록 화면을 새로고침합니다.
            st.rerun()

st.divider()

# 6. 전체 투표 현황 요약 보여주기 (보너스 기능)
total_likes = sum(st.session_state.likes.values())
st.caption(f"현재까지 눌린 총 하트 수: ❤️ {total_likes}개")
