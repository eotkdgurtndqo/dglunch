import streamlit as st

# 1. 웹페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="🍱")

# 2. 화면 맨 위 제목과 날짜 안내
st.title("🍱 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("가장 기대되는 메뉴 **딱 1개**만 골라 하트 버튼을 눌러주세요!")

st.divider()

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

# 4. 서버 공용 저장소 만들기 (핵심 해결 코드!)
# @st.cache_resource를 붙이면 모든 사용자가 공유하는 1개의 데이터가 서버에 유지됩니다.
# 나갔다 들어오거나 새로고침을 해도 숫자가 0으로 리셋되지 않습니다.
@st.cache_resource
def get_shared_votes():
    return {menu: 0 for menu in menu_list}

# 서버에 저장된 공용 투표함 불러오기
shared_likes = get_shared_votes()

# 5. 현재 브라우저 탭에서의 중복 클릭 방지용 기억 공간
if "has_voted" not in st.session_state:
    st.session_state.has_voted = False

if "voted_menu" not in st.session_state:
    st.session_state.voted_menu = None

# 6. 현재 가장 많이 뽑힌 메뉴(1등) 찾기
max_likes = max(shared_likes.values())

# 7. 메뉴를 한 줄씩 화면에 보여주기
for menu in menu_list:
    col1, col2 = st.columns([3, 1])
    current_likes = shared_likes[menu]

    with col1:
        # 1표 이상 득표했고 최고 득표수라면 왕관(👑) 표시
        if max_likes > 0 and current_likes == max_likes:
            st.markdown(f"#### 👑 {menu}")
        else:
            st.markdown(f"#### 🍽️ {menu}")

    with col2:
        if st.button(
            f"❤️ {current_likes}",
            key=f"btn_{menu}",
            use_container_width=True,
            disabled=st.session_state.has_voted,
        ):
            # 공용 투표함(shared_likes)의 숫자를 1 올립니다.
            shared_likes[menu] += 1
            st.session_state.has_voted = True
            st.session_state.voted_menu = menu
            st.rerun()

st.divider()

# 8. 투표 결과 안내 메시지 및 총 하트 수 표시
if st.session_state.has_voted:
    st.success(f"✅ **'{st.session_state.voted_menu}'**에 소중한 한 표를 완료했습니다!")
else:
    st.info("💡 원하는 메뉴의 하트를 눌러주세요!")

total_likes = sum(shared_likes.values())
st.caption(f"현재까지 누적된 총 하트 수: ❤️ {total_likes}개")
