import sqlite3
import pandas as pd
import numpy as np
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import random
from faker import Faker

# -------------------------------
# 1️⃣ Database Setup (SQLite)
# -------------------------------
conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    uid TEXT PRIMARY KEY,
    name TEXT,
    python_programming INTEGER,
    advanced_dbms INTEGER,
    advanced_computer_networks INTEGER,
    web_programming INTEGER,
    computing_aptitude INTEGER
)
""")
conn.commit()

# -------------------------------
# 2️⃣ Auto Generate Demo Data
# -------------------------------
fake = Faker()

cursor.execute("SELECT COUNT(*) FROM students")
count = cursor.fetchone()[0]

if count == 0:
    for i in range(60):
        uid = f"25MCA20{193+i}"
        name = fake.name()
        marks = [random.randint(40, 100) for _ in range(5)]

        cursor.execute("""
        INSERT INTO students VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (uid, name, *marks))

    conn.commit()

# -------------------------------
# 3️⃣ Streamlit Page Setup
# -------------------------------
st.set_page_config(page_title="🎓 Student Performance Analyzer", page_icon="📊", layout="wide")
st.title("🎓 Student Performance Analyzer")
st.markdown("##### Analyze and manage student marks with real-time visualization.")

# -------------------------------
# 4️⃣ Helper Functions
# -------------------------------
def fetch_data():
    df = pd.read_sql("SELECT * FROM students", conn)
    if not df.empty:
        df["average"] = df.iloc[:, 2:].mean(axis=1)
    return df


def add_student(uid, name, marks):
    try:
        cursor.execute("SELECT uid FROM students WHERE uid = ?", (uid,))
        if cursor.fetchone():
            st.warning(f"⚠️ UID '{uid}' already exists!")
            return

        cursor.execute("""
        INSERT INTO students VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (uid, name, *marks))

        conn.commit()
        st.success(f"✅ Student {name} added successfully!")

    except Exception as e:
        st.error(f"Error: {e}")


def delete_student(uid):
    cursor.execute("SELECT uid FROM students WHERE uid = ?", (uid,))
    if cursor.fetchone() is None:
        st.warning("⚠️ UID not found.")
        return

    cursor.execute("DELETE FROM students WHERE uid = ?", (uid,))
    conn.commit()
    st.success("🗑️ Student deleted successfully!")

# -------------------------------
# 5️⃣ Sidebar Menu
# -------------------------------
menu = ["🏠 Home", "➕ Add Student", "❌ Delete Student", "📊 Analysis Dashboard", "🏅 Top Performers"]
choice = st.sidebar.radio("Select Action", menu)

# -------------------------------
# 6️⃣ Home
# -------------------------------
if choice == "🏠 Home":
    st.header("📋 All Student Records")
    df = fetch_data()
    st.dataframe(df, use_container_width=True)

# -------------------------------
# 7️⃣ Add Student
# -------------------------------
elif choice == "➕ Add Student":
    st.header("➕ Add New Student Record")

    uid = st.text_input("Enter Student UID")
    name = st.text_input("Enter Student Name")

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1: python = st.number_input("Python Programming", 0, 100)
    with col2: dbms = st.number_input("Advanced DBMS", 0, 100)
    with col3: net = st.number_input("Adv. Comp Networks", 0, 100)
    with col4: web = st.number_input("Web Programming", 0, 100)
    with col5: apti = st.number_input("Computing Aptitude", 0, 100)

    if st.button("Save Student"):
        if uid and name:
            add_student(uid, name, [python, dbms, net, web, apti])
        else:
            st.warning("Please enter UID and Name.")

# -------------------------------
# 8️⃣ Delete Student
# -------------------------------
elif choice == "❌ Delete Student":
    st.header("❌ Delete Student Record")
    uid = st.text_input("Enter UID to Delete")

    if st.button("Delete"):
        delete_student(uid)

# -------------------------------
# 9️⃣ Analysis Dashboard
# -------------------------------
elif choice == "📊 Analysis Dashboard":
    df = fetch_data()
    st.header("📈 Subject-Wise & Overall Analysis")

    if not df.empty:
        subject_avgs = df.iloc[:, 2:7].mean().reset_index()
        subject_avgs.columns = ["Subject", "Average Marks"]

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📘 Average Marks by Subject")
            fig, ax = plt.subplots()
            sns.barplot(data=subject_avgs, x="Subject", y="Average Marks", ax=ax)
            plt.xticks(rotation=20)
            st.pyplot(fig)

        with col2:
            st.subheader("🔥 Correlation Heatmap")
            fig2, ax2 = plt.subplots()
            sns.heatmap(df.iloc[:, 2:7].corr(), annot=True, ax=ax2)
            st.pyplot(fig2)

        st.markdown("---")
        st.markdown(f"**Class Average:** {df['average'].mean():.2f}")
        st.markdown(f"**Highest Average:** {df['average'].max():.2f}")
        st.markdown(f"**Lowest Average:** {df['average'].min():.2f}")

    else:
        st.warning("No data available.")

# -------------------------------
# 🔟 Top Performers
# -------------------------------
elif choice == "🏅 Top Performers":
    df = fetch_data()
    st.header("🏆 Top Performers")

    if not df.empty:
        top_avg = df.sort_values("average", ascending=False).head(10)
        st.subheader("🏅 Top 10 Overall")
        st.dataframe(top_avg[["uid", "name", "average"]])

        subjects = [
            "python_programming",
            "advanced_dbms",
            "advanced_computer_networks",
            "web_programming",
            "computing_aptitude"
        ]

        for subj in subjects:
            st.markdown(f"### 📘 {subj.replace('_', ' ').title()}")
            top_subj = df[["uid", "name", subj]].sort_values(subj, ascending=False).head(10)

            fig, ax = plt.subplots()
            sns.barplot(data=top_subj, x="name", y=subj, ax=ax)
            plt.xticks(rotation=45)
            st.pyplot(fig)