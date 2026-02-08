from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required




def home(request):
    return render(request, 'home.html')


def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


def student_create(request):

    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            college=request.POST['college'],
            email=request.POST['email'],
            course=request.POST['course'],
        )
        return redirect('student_list')

    return render(request, 'student_create.html')


def student_update(request, id):

    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.college = request.POST['college']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.save()

        return redirect('student_list')

    return render(request, 'student_update.html', {'student': student})


def student_delete(request, id):

    student = get_object_or_404(Student, id=id)
    student.delete()

    return redirect('student_list')




# REGISTER
def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


# LOGIN
def user_login(request):

    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')

    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


# LOGOUT
def user_logout(request):
    logout(request)
    return redirect('home')
