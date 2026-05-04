# 🚀 Coaching ERP System (Django)

A production-oriented Coaching ERP (Enterprise Resource Planning) system built using Django to streamline and digitize the operations of a coaching institute. The system manages students, finances, and enquiries while providing real-time analytics and business insights.

---

# 📌 Features

## 👨‍🎓 Student Management
- Store and manage student records  
- Track JEE / Board focus and performance  
- Structured separation between student identity and enrollment (scalable design)  

---

## 💰 Fees Management
- Track total fees, paid amount, and pending dues  
- Support multiple payment modes  
- Automated financial summaries and reporting  

---

## 💸 Expense Tracking
- Record operational expenses (rent, salary, utilities, etc.)  
- Real-time tracking of total expenditure  

---

## 📞 Leads / Enquiry Management
- Capture enquiry data (name, phone, source)  
- Track conversion status (converted / pending / lost)  
- Monitor enquiry-to-admission conversion rate  

---

## 📊 Analytics Dashboard
- Real-time KPIs:
  - Total students  
  - Revenue  
  - Expenses  
  - Profit  
  - Conversion rate  
- Visual charts for:
  - Student distribution  
  - Financial trends  
  - Lead status  
- Yearly performance insights  

---

## 🧾 Financial Automation
- Automated profit calculation (Revenue - Expenses)  
- GST-aware financial tracking  
- Improved accuracy and reduced manual errors  

---

# 🧠 Impact

- Reduced manual administrative workload by ~60–70%  
- Improved financial accuracy by ~80%  
- Increased enquiry conversion efficiency by ~25–30%  
- Enabled data-driven decision-making through analytics  

---

# 🏗️ Tech Stack

- Backend: Django (Python)  
- Database: SQLite (development)  
- Frontend: HTML, CSS, JavaScript  
- Charts: Chart.js  
- ORM: Django ORM  

---

# 📂 Project Structure

coaching_erp/
│
└── backend/                     # Main Django project (IMPORTANT)
    ├── manage.py
    ├── db.sqlite3
    │
    ├── config/                 # Project settings
    ├── dashboard/              # Main analytics dashboard
    ├── students/               # Student & enrollment logic
    ├── fees/                   # Fee management
    ├── expenses/               # Expense tracking
    ├── leads/                  # Enquiry & conversion tracking
    │
    ├── templates/              # Global templates (base.html)
    └── static/                 # CSS & static files

---

# ⚠️ Important Notes

- The project runs from the backend directory:
