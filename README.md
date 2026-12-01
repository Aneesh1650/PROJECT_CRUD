# Project : CRUD Application Development using Bootstrap & Django
**Date :** 01-12-2026

## AIM
To develop a Django-based CRUD web application using Bootstrap to perform Create, Read, Update, and Delete operations on student records.

## ALGORITHM
1. Create a Django project and application.
2. Define the Student model with required fields such as Name and Email.
3. Configure the SQLite database and run migrations.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the Home view to retrieve and display student records.
6. Create the Add view to insert new student records into the database.
7. Create the Update view to modify existing student records.
8. Create the Delete view to remove student records from the database.
9. Design the web pages using Bootstrap with forms, tables, and responsive buttons.
10. Run the Django server and test all CRUD operations through the web browser.

## PROGRAM

### 1. `students/models.py`
```python
from django.db import models

class Student(models.Model):
    roll_no = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    department = models.CharField(max_length=50)
    year = models.IntegerField()

    def __str__(self):
        return f"{self.roll_no} - {self.name}"
```

### 2. `config/urls.py`
```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
]
```

### 3. `students/urls.py`
```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_student, name='add_student'),
    path('update/<int:id>/', views.update_student, name='update_student'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
]
```

### 4. `students/views.py`
```python
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

# READ: Home view to retrieve and display student records
def home(request):
    students = Student.objects.all().order_by('roll_no')
    return render(request, 'students/home.html', {'students': students})

# CREATE: Add view to insert new student records
def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            roll_no=request.POST['roll_no'],
            name=request.POST['name'],
            email=request.POST['email'],
            department=request.POST['department'],
            year=request.POST['year'],
        )
        return redirect('home')
    return render(request, 'students/student_form.html', {'action': 'Add'})

# UPDATE: Update view to modify existing student records
def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.roll_no = request.POST['roll_no']
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.department = request.POST['department']
        student.year = request.POST['year']
        student.save()
        return redirect('home')
    return render(request, 'students/student_form.html', {'student': student, 'action': 'Update'})

# DELETE: Delete view to remove student records
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.delete()
        return redirect('home')
    return render(request, 'students/delete_confirm.html', {'student': student})
```

### 5. `students/templates/students/base.html`
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student CRUD - Django & Bootstrap</title>
    <link href="[https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css](https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css)" rel="stylesheet">
</head>
<body class="bg-light">
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary shadow-sm mb-4">
        <div class="container">
            <a class="navbar-brand fw-bold" href="{% url 'home' %}">Student Record Manager</a>
        </div>
    </nav>

    <div class="container">
        {% block content %}{% endblock %}
    </div>

    <script src="[https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js](https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js)"></script>
</body>
</html>
```

### 6. `students/templates/students/home.html`
```html
{% extends 'students/base.html' %}

{% block content %}
<div class="card shadow-sm">
    <div class="card-header bg-white d-flex justify-content-between align-items-center py-3">
        <h4 class="mb-0 text-primary">Student Records</h4>
        <a href="{% url 'add_student' %}" class="btn btn-success">+ Add Student</a>
    </div>
    <div class="card-body">
        <div class="table-responsive">
            <table class="table table-striped table-hover table-bordered align-middle mb-0">
                <thead class="table-dark">
                    <tr>
                        <th>Roll No</th>
                        <th>Name</th>
                        <th>Email</th>
                        <th>Department</th>
                        <th>Year</th>
                        <th class="text-center" style="width: 180px;">Actions</th>
                    </tr>
                </thead>
                <tbody>
                    {% for student in students %}
                    <tr>
                        <td class="fw-semibold">{{ student.roll_no }}</td>
                        <td>{{ student.name }}</td>
                        <td>{{ student.email }}</td>
                        <td><span class="badge bg-info text-dark">{{ student.department }}</span></td>
                        <td>Year {{ student.year }}</td>
                        <td class="text-center">
                            <a href="{% url 'update_student' student.id %}" class="btn btn-warning btn-sm me-1">Update</a>
                            <a href="{% url 'delete_student' student.id %}" class="btn btn-danger btn-sm">Delete</a>
                        </td>
                    </tr>
                    {% empty %}
                    <tr>
                        <td colspan="6" class="text-center text-muted py-4">
                            No student records available. Click <strong>+ Add Student</strong> to insert a record.
                        </td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
    </div>
</div>
{% endblock %}
```

### 7. `students/templates/students/student_form.html`
```html
{% extends 'students/base.html' %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-md-7 col-lg-6">
        <div class="card shadow-sm">
            <div class="card-header bg-primary text-white">
                <h4 class="mb-0">{{ action }} Student Record</h4>
            </div>
            <div class="card-body p-4">
                <form method="POST">
                    {% csrf_token %}
                    <div class="mb-3">
                        <label class="form-label fw-semibold">Roll Number</label>
                        <input type="text" name="roll_no" class="form-control" placeholder="e.g., CS101" value="{{ student.roll_no|default:'' }}" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label fw-semibold">Full Name</label>
                        <input type="text" name="name" class="form-control" placeholder="Enter student name" value="{{ student.name|default:'' }}" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label fw-semibold">Email Address</label>
                        <input type="email" name="email" class="form-control" placeholder="student@example.com" value="{{ student.email|default:'' }}" required>
                    </div>
                    <div class="mb-3">
                        <label class="form-label fw-semibold">Department</label>
                        <input type="text" name="department" class="form-control" placeholder="e.g., CSE, ECE, IT" value="{{ student.department|default:'' }}" required>
                    </div>
                    <div class="mb-4">
                        <label class="form-label fw-semibold">Year</label>
                        <input type="number" name="year" class="form-control" min="1" max="5" placeholder="1 to 4" value="{{ student.year|default:'' }}" required>
                    </div>
                    <div class="d-flex gap-2">
                        <button type="submit" class="btn btn-primary">{{ action }} Student</button>
                        <a href="{% url 'home' %}" class="btn btn-secondary">Cancel</a>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
```

### 8. `students/templates/students/delete_confirm.html`
```html
{% extends 'students/base.html' %}

{% block content %}
<div class="row justify-content-center">
    <div class="col-md-6">
        <div class="card border-danger shadow-sm">
            <div class="card-header bg-danger text-white">
                <h4 class="mb-0">Confirm Deletion</h4>
            </div>
            <div class="card-body p-4">
                <p class="fs-5">Are you sure you want to delete <strong>{{ student.name }}</strong> ({{ student.roll_no }})?</p>
                <p class="text-muted small">This action cannot be undone.</p>
                <form method="POST" class="d-flex gap-2 mt-3">
                    {% csrf_token %}
                    <button type="submit" class="btn btn-danger">Yes, Delete</button>
                    <a href="{% url 'home' %}" class="btn btn-secondary">Cancel</a>
                </form>
            </div>
        </div>
    </div>
</div>
{% endblock %}
```

## OUTPUT

### 1. Create Operation (Add Student)
![Create Student](screenshots/add%20student.png)

### 2. Read Operation (Student Records Table)
![Read Students](screenshots/home%20page.png)

### 3. Update Operation (Modify Student)
![Update Student](screenshots/update%20page.png)

### 4. Delete Operation (Confirm Deletion)
![Delete Student](screenshots/delete%20page.png)

## RESULT
A Django-based CRUD web application was successfully developed using Bootstrap to perform Create, Read, Update, and Delete operations on student records with SQLite as the backend database.
