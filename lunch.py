import streamlit as st

# 1. 웹페이지 기본 설정 (브라우저 탭 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 화면 맨 위 제목과 날짜 안내
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("가장 기대되는 메뉴 **딱 1개**만 골라 하트 버튼을 눌러주세요!")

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

# 4. 데이터 저장 공간(session_state) 초기화
# likes: 각 메뉴별 득표수를 저장하는 딕셔너리
if "likes" not in st.session_state:
    st.session_state.likes = {menu: 0 for menu in menu_list}

# has_voted: 현재 접속한 사용자가 이미 투표했는지 여부 (True / False)
if "has_voted" not in st.session_state:
    st.session_state.has_voted = False

# voted_menu: 사용자가 어떤 메뉴에 투표했는지 이름 저장
if "voted_menu" not in st.session_state:
    st.session_state.voted_menu = None

# 5. 현재 가장 많이 뽑힌 메뉴(1등) 찾기
# 전체 득표수 중 가장 큰 숫자(최댓값)를 구합니다.
max_likes = max(st.session_state.likes.values())

# 6. 메뉴를 한 줄씩 화면에 보여주기
for menu in menu_list:
    # 한 줄을 왼쪽(메뉴 이름)과 오른쪽(하트 버튼) 두 칸으로 나눕니다. (비율 3 : 1)
    col1, col2 = st.columns([3, 1])

    # 현재 메뉴의 득표수 가져오기
    current_likes = st.session_state.likes[menu]

    with col1:
        # 1표 이상 득표했고, 현재 메뉴가 최고 득표수(1등)라면 왕관(👑) 씌우기
        if max_likes > 0 and current_likes == max_likes:
            st.markdown(f"#### 👑 {menu}")
        else:
            st.markdown(f"#### 🍽️ {menu}")

    with col2:
        # 사용자가 이미 투표했다면(has_voted == True) 버튼을 비활성화(disabled)하여 중복 선택 방지
        if st.button(
            f"❤️ {current_likes}",
            key=f"btn_{menu}",
            use_container_width=True,
            disabled=st.session_state.has_voted,
        ):
            # 버튼을 처음 눌렀을 때 실행되는 부분
            st.session_state.likes[menu] += 1  # 해당 메뉴 하트 1 증가
            st.session_state.has_voted = True
