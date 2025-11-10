import streamlit as st

st.title("마당 서점 고객 주문 검색")

try:
    conn = st.connection("madang_db", type="sql", url="duckdb:///madang.db")
except Exception as e:
    st.error(f"데이터베이스 연결 오류: {e}")
    st.error("'.streamlit/secrets.toml' 파일에 DB 연결 정보를 올바르게 설정했는지 확인하세요.")
    st.stop() 


customer_name = st.text_input("고객 이름을 입력하세요:", placeholder="예: 박지성")

if st.button("검색하기"):
    if customer_name:

        sql = """
        SELECT o.orderid, c.name, b.bookname, o.saleprice, o.orderdate 
        FROM Customer c, Orders o, Book b
        WHERE c.name = :customer_name 
          AND c.custid = o.custid 
          AND b.bookid = o.bookid;
        """
        
        try:
            result_df = conn.query(sql, params={"customer_name": customer_name})
            if not result_df.empty:
                st.dataframe(result_df)
            else:
                st.warning(f"'{customer_name}' 님의 주문 내역이 없습니다.")
        
        except Exception as e:
            st.error(f"쿼리 실행 중 오류가 발생했습니다: {e}")
            
    else:
        # 입력 없이 버튼을 누른 경우
        st.info("고객 이름을 입력한 후 '검색하기' 버튼을 눌러주세요.")