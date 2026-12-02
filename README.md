
# NextGen Jobs 🚀
### A Web-Based Job Portal and Recruitment Management System

NextGen Jobs is a web-based job portal developed using Python and Django. It connects job seekers with recruiters through a centralized platform where users can explore job opportunities, publish vacancies, submit applications, and manage recruitment activities.

---

## 🌟 Key Features

### 👤 Job Seeker
- User registration and login
- Profile creation and management
- Browse available job opportunities
- Search and filter jobs
- Apply for jobs
- Track application status
- Skill-based job recommendations

### 🏢 Recruiter
- Recruiter registration and authentication
- Company profile management
- Create, update, and delete job posts
- View job applicants
- Manage application statuses
- Monitor recruitment activities

### 🛡️ Administrator
- Administrative dashboard
- User management
- Job category management
- Job post management
- Application management
- Dashboard statistics and analytics

### 🔐 Authentication
- Secure user authentication
- Role-based access control
- Google social login
- Separate dashboards for different user roles

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Django | Web Framework |
| SQLite | Database |
| HTML5 | Web Structure |
| CSS3 | Styling |
| JavaScript | Frontend Interaction |
| Bootstrap 5 | Responsive Design |
| Bootstrap Icons | Icons |
| Font Awesome | Icons |
| Chart.js | Dashboard Analytics |
| Django Allauth | Authentication |

---

## 📂 Project Structure

```text
NextGen-Jobs/
│
├── accounts/
├── jobs/
├── applications/
├── recruiters/
├── seekers/
├── dashboard/
│
├── templates/
├── static/
├── media/
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: Folder names are illustrative. Refer to the actual project structure.*

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Md-Ramin-Hossain/NextGen-Jobs-.git
```

### 2. Navigate to Project Directory

```bash
cd NextGen-Jobs-
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file if your project uses environment variables.

Configure the required Django settings, including:

- SECRET_KEY
- DEBUG
- ALLOWED_HOSTS
- Database credentials (if applicable)

Never upload secret credentials to GitHub.

### 7. Apply Database Migrations

```bash
python manage.py migrate
```

### 8. Create Superuser

```bash
python manage.py createsuperuser
```

### 9. Run Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```
## 🔮 Future Improvements

- Advanced job recommendation system
- Email notifications
- Resume upload and management
- Advanced recruitment analytics
- Additional social authentication providers
- Improved job search functionality

---

## 👨‍💻 Developer

**Md. Ramin Hossain**

**Project Name:** NextGen Jobs

**Project Type:** Web-Based Job Portal and Recruitment Management System

**Institution:** Northern University Bangladesh

**Course:** CSE 4389 – Field Work (Industrial Training)

**Project Duration:** June 2026 – November 2026

---

## 🎓 Academic Purpose

This project was developed as part of the Industrial Training program to gain practical experience in web application development, database management, authentication, and full-stack development using Python and Django.

---

## 📄 License

This project is developed for academic and educational purposes.
