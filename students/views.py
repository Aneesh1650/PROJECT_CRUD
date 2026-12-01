from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def home(request):
    students = Student.objects.all().order_by('roll_no')
    return render(request, 'students/home.html', {'students': students})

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

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.delete()
        return redirect('home')
    return render(request, 'students/delete_confirm.html', {'student': student})