import streamlit as st
import pandas as pd

st.title("📊 Cleaning data tool ")

# 1. رفع الملف
uploaded_file = st.file_uploader(" Upload a CSV file 📂 ", type=["csv"])

if uploaded_file is not None:
    # 2. قراءة البيانات
    df = pd.read_csv(uploaded_file)

    st.subheader("Original Data 📄 (first 5)")
    st.write(df.head())

    # 3. تنظيف البيانات
    df_clean = df.drop_duplicates()
    df_clean = df_clean.dropna()

    st.subheader("After cleaning 🧹 (first 5)")
    st.write(df_clean.head())

    # 4. معلومات عامة
    st.subheader("information about the data ℹ️")
    st.write(f"row number : {df_clean.shape[0]}")
    st.write(f"column number : {df_clean.shape[1]}")
    st.write(df_clean.dtypes)

    # 5. إحصائيات وصفية
    st.subheader("Descriptive Statistics 📊")
    st.write(df_clean.describe())

    # 6. حفظ البيانات النظيفة
    data = uploaded_file.name.replace(".csv", " (cleaned).csv")

    
    st.subheader("Download Cleaned Data 📥")
    csv = df_clean.to_csv(index=False).encode('utf-8')
    
    st.download_button("Download", csv, data, "text/csv")
    st.success("File uploaded and processed successfully! 🎉")
else:
    st.info("Please upload a CSV file to get started 👆")
