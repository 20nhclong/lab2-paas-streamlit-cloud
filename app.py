import streamlit as st

st.title("Cloud PaaS Demo - Updated Version")
st.write("ứng dụng này dc xay dựng = pu và streamlit")
name = st.text_input("nhập tên của bạn")
if name:
    st.write(f"xin chào {name}!")

st.subheader("ý nghĩa của cloud")
st.write("khi triển khai trên streamlit cloud, ứng dụng này sẽ chạy trên nền tảng PaaS")
