
from pathlib import Path
import pandas as pd
import streamlit as st

st.set_page_config(page_title="부산 카드 소비 대시보드", layout="wide")
st.title("부산 행정동별 카드 소비 패턴")
st.caption("2025년 12월 · 24시간 관측 행정동 · GMM 2개 군집")

df = pd.read_csv(Path(__file__).with_name("results.csv"))
df["점심(%)"] = df["점심비중"] * 100
df["저녁(%)"] = df["저녁비중"] * 100
df["군집명"] = df["군집"].map(lambda x: f"군집 {x}")

left, right = st.columns(2)
left.metric("분석 행정동", f"{len(df)}곳")
right.metric("선택 모델의 검증 실루엣", "0.500")
st.caption("같은 선택 조건을 통과한 K-means 2개 군집: 0.498")

st.subheader("군집별 평균 결제금액 비중")
평균 = df.groupby("군집명")[["점심(%)", "저녁(%)"]].mean()
st.bar_chart(평균)

st.subheader("군집별 저녁 결제금액 비중 상위 5곳")
선택 = st.selectbox("군집 선택", sorted(df["군집명"].unique()))
상위 = df[df["군집명"] == 선택].nlargest(5, "저녁(%)")
st.dataframe(
    상위[["행정동", "저녁(%)", "건당금액"]].round(
        {"저녁(%)": 1, "건당금액": 0}
    ),
    hide_index=True
)

st.subheader("마케팅 전략 제안")
st.write(
    "가야2동의 저녁 결제금액 비중은 36.1%였다. "
    "점포 자체 결제 내역에서도 저녁 수요가 높다면, "
    "17~21시에 저녁 세트와 지역 광고를 소규모로 시험하고 "
    "같은 요일의 주문 건수와 광고·할인비 반영 후 이익을 비교한다."
)
st.caption("카드 결제 비중은 방문자 수나 개별 점포 매출이 아닙니다.")
st.markdown(
    "[출처: 공공데이터포털 부산시 카드 이용금액 및 건수 API]"
    "(https://www.data.go.kr/data/15164416/openapi.do)"
)
