# EduLink – Faculty Student Notice System

EduLink is a web-based application that improves communication between faculty and students by providing a centralized platform for posting notices and tracking whether students have read them.

---

## 🎯 Problem Statement
In colleges, important notices are usually shared through WhatsApp groups or verbally. Many students miss these updates and faculty have no way to confirm who actually received the information.

---

## 💡 Solution
EduLink provides:
- A single platform for all academic notices
- Read status tracking
- Transparency between faculty and students

---

## 🛠 Tech Stack
- Python (Flask)
- SQLite
- HTML, CSS
- Git & GitHub

---

## ✨ Features
- Faculty login
- Student login
- Faculty can post notices
- Students can mark notices as read
- Faculty can see who has read each notice
- Clean UI with CSS styling

---
## 📂 Project Structure
EduLink/
│
├── app.py
├── create_db.py
├── requirements.txt
├── static/
│ └── style.css
├── templates/
│ ├── login.html
│ ├── student_dashboard.html
│ ├── faculty_dashboard.html
│ ├── create_post.html
│ └── view_reads.html
└── README.md


---

## ▶ How to Run

1. Install Python   

2. Install Flask:
```bash
pip install flask

3. Create database:
python create_db.py

4.Run the app:
python app.py

5.Open browser:
http://127.0.0.1:5000/

👨‍🏫 Use Case
Faculty can ensure students have read notices
Students get all academic updates in one place
Reduces miscommunication

📌 Future Enhancements
File upload for assignments
Email notifications
Mobile responsive UI
Live deployment



