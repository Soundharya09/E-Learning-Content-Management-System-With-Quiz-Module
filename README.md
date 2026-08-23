<div align="center">
  <h1>🎓 E-Learning Content Management System (CMS)</h1>
  <p><i>A Full-Stack Web Application for Course Delivery, Auto-Graded Assessment, and Student Progress Tracking</i></p>

  ![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python&logoColor=white)
  ![Flask](https://img.shields.io/badge/Flask-Framework-black?style=for-the-badge&logo=flask&logoColor=white)
  ![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
  ![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
  ![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
  ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
</div>

<br>

A robust and modern e-learning platform designed to digitize course delivery and assessment. This application provides a comprehensive environment for **Instructors** to build rich courses with multimedia content and auto-graded quizzes, while offering **Students** an intuitive interface to learn, take assessments, and track their progress in real time.

---

## 🚀 Key Features

### 👨‍🏫 For Instructors
* **Course Management:** Create, edit, and organize courses with rich multimedia (videos, PDFs, notes).
* **Module Organization:** Group content logically into chapters with drag-and-drop file uploads.
* **Quiz Builder:** Build interactive quizzes with multiple-choice and true/false questions. Define correct answers, marks, and optional time limits.
* **Student Tracking:** Monitor enrollments and view deep analytics on student performance.

### 👩‍🎓 For Students
* **Course Enrollment:** Browse the catalog of available courses and enroll effortlessly.
* **Interactive Learning:** Consume video lectures and read materials in a beautifully designed module viewer.
* **Instant Assessments:** Take quizzes, battle the countdown timer, and receive real-time grading and detailed feedback.
* **Progress Dashboard:** Track your module completion percentages and visualize your quiz score history over time.

---

## 🛠️ Technology Stack

* **Backend Framework:** Python & Flask (Flask-SQLAlchemy, Flask-Login, Flask-WTF)
* **Database:** MySQL 8.0 (Managed via SQLAlchemy ORM)
* **Frontend:** HTML5, CSS3, Vanilla JavaScript (ES6)
* **Styling Framework:** Tailwind CSS / Bootstrap 5
* **UI Libraries:** Chart.js (Progress tracking), SweetAlert2 / Toastify.js (Notifications), AOS.js (Animations)

---

## 📂 System Architecture

The application is built on a highly scalable three-tier client-server-database architecture:
1. **Presentation Layer:** Jinja2-rendered HTML pages combined with responsive CSS and JavaScript for a dynamic, modern UI/UX.
2. **Business Logic Layer:** Flask application handling routing, authentication, RBAC (Role-Based Access Control), quiz auto-grading, and progress computation.
3. **Data Layer:** Normalized MySQL database designed for maximum referential integrity across users, courses, modules, quizzes, and progress records.

---

## ⚙️ Getting Started

### Prerequisites
* Python 3.10 or higher
* MySQL Server (8.0+)
* Git

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Soundharya09/E-Learning-Content-Management-System-With-Quiz-Module.git
   cd E-Learning-Content-Management-System-With-Quiz-Module
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the Environment:**
   Set up your MySQL database and update the database connection in your `.env` file or `app/config.py`:
   ```env
   SQLALCHEMY_DATABASE_URI=mysql+pymysql://username:password@localhost/elearning_db
   SECRET_KEY=your_super_secret_key_here
   ```

5. **Initialize the Database:**
   ```bash
   # Run the provided setup scripts or use Flask-Migrate
   python scripts/create_db.py
   python scripts/seed_db.py  # Optional: Seed with initial data
   ```

6. **Run the Application:**
   ```bash
   python run.py
   ```
   The application will be available at `http://localhost:5000`.

---

## 🔒 Security Measures
* **Authentication:** Passwords securely hashed using Werkzeug's PBKDF2/SHA-256 algorithm.
* **Protection:** Complete CSRF protection on all forms via Flask-WTF.
* **Injection Prevention:** Parameterized database queries utilizing SQLAlchemy ORM to prevent SQL Injection.
* **Access Control:** Strict Role-Based Access Control (RBAC) to ensure absolute isolation between Instructor and Student routes.
* **File Validation:** Strict type and size restrictions on file uploads to prevent malicious payloads.

---

## 🌟 Future Enhancements
- [ ] Auto-generated PDF certificates upon course completion.
- [ ] Discussion forums and Q&A sections per course for peer interaction.
- [ ] Payment gateway integration for premium/paid courses.
- [ ] Advanced analytics dashboard with exportable reports.
- [ ] Dedicated Native Mobile App integrations using Flask APIs.

---

> **Note:** This project is prepared for academic / portfolio submission and serves as a production-quality foundation for an EdTech deployment.


## 👤 Author
### Soundharya Sundaram Iyer

### 📌 Feel free to connect with me on LinkedIn and explore more projects on GitHub.
### GitHub: https://github.com/Soundharya09
### LinkedIn: https://www.linkedin.com/in/soundharyaiyer09

### If you like this project, feel free to ⭐ star it!!!!!
