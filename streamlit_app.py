import streamlit as st

# [데이터] 제품별 가격 정의
price_opt = [10000, 20000, 30000, 40000, 50000, 100000]

# [UI] 웹 페이지 제목
st.title("🛍️ 제품 가격 및 할인 계산기")
st.subheader("원하시는 제품과 할인 혜택을 입력하세요.")
st.divider()

# ---------------------------------------------------------
# STEP 1: 제품 선택 (Dropdown 메뉴)
# ---------------------------------------------------------
options = [f"{i+1}번 ({price:,}원)" for i, price in enumerate(price_opt)]
selected_option = st.selectbox("원하시는 제품의 번호를 입력해주세요 (1~6번)", options)

# 선택된 제품의 인덱스로 실제 가격 매칭
selected_index = options.index(selected_option)
base_price = price_opt[selected_index]

st.info(f"선택하신 제품의 기본 가격은 **{base_price:,}원**입니다.")

# ---------------------------------------------------------
# STEP 2: 할인 정보 입력 및 계산
# ---------------------------------------------------------
discount_input = st.text_input("할인율(예: 10%) 또는 할인가(예: 5000)를 입력하세요")

if discount_input:  # 입력값이 있을 때만 실행
    try:
        # 케이스 A: 할인율 (%) 입력 시
        if "%" in discount_input:
            rate = float(discount_input.replace("%", "").strip())
            final_price = int(base_price * (1 - rate / 100))
            st.success(f"🎉 {rate}% 할인 적용 완료!")
            
        # 케이스 B: 할인가 (원) 입력 시
        else:
            amt = float(discount_input.strip())
            final_price = int(base_price - amt)
            st.success(f"🎉 {int(amt):,}원 할인 적용 완료!")
        
        # 예외 처리: 마이너스 금액 방지
        if final_price < 0:
            final_price = 0
            
        # ---------------------------------------------------------
        # STEP 3: 최종 결과 대시보드 출력
        # ---------------------------------------------------------
        st.metric(label="최종 결제 금액", value=f"{final_price:,} 원")
        
    except ValueError:
        st.error("⚠️ 올바른 형식으로 입력해 주세요. (예: 10% 또는 5000)")