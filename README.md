# django-gradebook

A simple Django web app for entering and viewing student results.

![Python](https://img.shields.io/badge/Python-3.10+-blue) ![Django](https://img.shields.io/badge/Django-4.x-green) 
---

## Features

- Add students with name and roll number
- Add results (subject + score) for any student
- View all results in a clean list with auto-calculated grade
- Grade logic — **Pass** if score ≥ 50, else **Fail**
- Search results by student name or roll number

---

## Tech Stack

- **Backend** — Django (Python)
- **Database** — SQLite (default)
- **Frontend** — Bootstrap 5, Font Awesome

---

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/your-username/django-gradebook.git
cd django-gradebook
```

### 2. Install dependencies

```bash
pip install django
```

### 3. Apply migrations

```bash
python manage.py migrate
```

### 4. Run the server

```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000** in your browser.

---

## Project Structure

```
django-gradebook/
├── manage.py
├── student_result_project/
│   ├── settings.py
│   └── urls.py
└── results/
    ├── models.py         # Student & Result models
    ├── views.py          # add_student, add_result, result_list
    ├── forms.py          # StudentForm, ResultForm
    ├── urls.py
    └── templates/
        └── results/
            ├── base.html
            ├── add_student.html
            ├── add_result.html
            └── result_list.html
```

---

## Models

**Student**
| Field | Type |
|---|---|
| name | CharField |
| roll_number | CharField (unique) |

**Result**
| Field | Type |
|---|---|
| student | ForeignKey → Student |
| subject | CharField (max 50) |
| score | IntegerField |
| grade | Property (Pass / Fail) |

---

## Pages

| Page | URL |
|---|---|
| Result list | `/results/` |
| Add student | `/students/add/` |
| Add result | `/results/add/` |
| Search | `/results/?q=name` |

---
