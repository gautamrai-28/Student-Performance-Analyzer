🎓 Student Performance Analyzer

A web-based application built using Python, Streamlit, and SQLite to manage and analyze student academic performance with interactive visualizations.

🚀 Live Demo

Deployed on Streamlit Community Cloud


(https://student-performance-analyzerr.streamlit.app/


📌 Features

📋 View all student records

➕ Add new student data

❌ Delete student records

📊 Subject-wise performance analysis

🔥 Correlation heatmap

🏆 Top 10 performers (overall & subject-wise)

🎯 Automatic demo data generation

💾 SQLite database (no external DB required)



🛠️ Tech Stack

Python

Streamlit

SQLite

Pandas

Matplotlib

Seaborn

Faker (for demo data)



📂 Project Structure
Student-Performance-Analyzer/
│
├── app.py
├── requirements.txt
├── students.db  (auto-generated)
└── README.md


⚙️ Installation & Run Locally

1️⃣ Clone the repository
git clone https://github.com/YOUR_USERNAME/Student-Performance-Analyzer.git
cd Student-Performance-Analyzer
2️⃣ Install dependencies
pip install -r requirements.txt
3️⃣ Run the app
streamlit run app.py


🗄️ Database Information

Uses SQLite (lightweight & file-based)

Database file: students.db

Automatically creates table on first run

Automatically inserts 60 demo student records if empty



📊 Dashboard Overview

Subject-wise average marks

Class average

Highest & lowest performers

Correlation heatmap between subjects



Top 10 performers ranking

🎯 Future Improvements

🔐 Admin authentication

📤 CSV upload support

📈 Performance prediction using ML

🎨 Enhanced UI/UX styling



👨‍💻 Author

Gautam Rai
Student | MCA




⭐ If You Like This Project

Give it a ⭐ on GitHub!
