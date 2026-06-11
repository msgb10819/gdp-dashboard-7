import streamlit as st

# 1. 도서 데이터 (도서명: 위치)
library_data = {
    "파이썬 코딩 바이블": "A구역 3번 서가",
    "이것이 자바다": "A구역 5번 서가",
    "해리포터와 마법사의 돌": "B구역 1번 서가",
    "어린왕자": "C구역 2번 서가"
}

# [명령문] 스트림릿 웹 화면 타이틀 설정
st.title("📚 도서 위치 검색 시스템")
st.write("찾으시는 책의 제목을 입력하면 위치를 알려드립니다.")

# [명령문] 스트림릿 입력창으로 사용자 입력 받기
search_title = st.text_input("책 제목을 입력하세요:")

# 검색 버튼 생성 [명령문]
if st.button("검색하기"):
    # 입력값이 비어있지 않은지 확인하는 [조건문]
    if search_title:
        is_found = False
        
        # [반복문] 도서 데이터의 책 제목들을 하나씩 꺼내어 확인
        for book_name in library_data:
            
            # [조건문] 입력한 검색어가 책 제목에 포함되어 있는지 확인
            if search_title in book_name:
                # [명령문] 스트림릿 화면에 결과 출력 (초록색 알림창)
                st.success(f"📖 검색하신 책: {book_name}")
                st.info(f"📍 도서 위치: {library_data[book_name]}")
                is_found = True
                break # 책을 찾았으므로 반복문 종료 [명령문]
                
        # [조건문] 반복문이 끝날 때까지 책을 찾지 못했다면 실행
        if is_found == False:
            # [명령문] 스트림릿 화면에 경고 출력 (빨간색 알림창)
            st.error("❌ 죄송합니다. 해당 도서는 본 도서관에 없습니다.")
            
    else:
        # [조건문] 입력창에 아무것도 안 쓰고 버튼을 눌렀을 때
        st.warning("⚠️ 검색어를 입력해주세요!")
