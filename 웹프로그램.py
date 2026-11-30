# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import streamlit as st

st.set_page_config(page_title="만능 단위 변환기", page_icon="🔄", layout="centered")

st.title("🔄 만능 단위 변환기")
st.write("해외 직구나 여행 시 필요한 길이, 온도, 무게 단위를 빠르고 정확하게 변환해 주는 웹 애플리케이션입니다.")
st.divider()

category = st.sidebar.radio(
    "[단위 선택]\n변환할 단위를 선택하세요",
    ("길이", "온도", "무게")
)

if category == "길이":
    st.subheader("📏 길이 변환 : cm ↔ inch")
    val = st.number_input("변환할 값을 입력하세요", value=1.0, format="%.2f")
    col1, col2 = st.columns(2)
    with col1:
        in_unit = st.radio("입력단위", ("cm", "inch"), key="len_in")
    with col2:
        out_unit = st.radio("출력단위", ("cm", "inch"), key="len_out")

    if st.button("변환하기"):
        if in_unit == out_unit:
            result = val
        elif in_unit == "cm" and out_unit == "inch":
            result = val / 2.54
        else:
            result = val * 2.54
        st.success(f"결과 : {val} {in_unit} = {result:.2f} {out_unit}")

elif category == "온도":
    st.subheader("🌡️ 온도 변환 : 섭씨(°C) ↔ 화씨(°F)")
    val = st.number_input("변환할 값을 입력하세요", value=100.0, format="%.2f")
    col1, col2 = st.columns(2)
    with col1:
        in_unit = st.radio("입력단위", ("화씨", "섭씨"), key="temp_in")
    with col2:
        out_unit = st.radio("출력단위", ("화씨", "섭씨"), key="temp_out")

    if st.button("변환하기"):
        if in_unit == out_unit:
            result = val
        elif in_unit == "화씨" and out_unit == "섭씨":
            result = (val - 32) / 1.8
        else:
            result = (val * 1.8) + 32
        st.success(f"결과 : {val} {in_unit} = {result:.2f} {out_unit}")

elif category == "무게":
    st.subheader("⚖️ 무게 변환 : kg ↔ lbs")
    val = st.number_input("변환할 값을 입력하세요", value=1.0, format="%.2f")
    col1, col2 = st.columns(2)
    with col1:
        in_unit = st.radio("입력단위", ("kg", "lbs"), key="weight_in")
    with col2:
        out_unit = st.radio("출력단위", ("kg", "lbs"), key="weight_out")

    if st.button("변환하기"):
        if in_unit == out_unit:
            result = val
        elif in_unit == "kg" and out_unit == "lbs":
            result = val * 2.20462
        else:
            result = val / 2.20462
        st.success(f"결과 : {val} {in_unit} = {result:.2f} {out_unit}")