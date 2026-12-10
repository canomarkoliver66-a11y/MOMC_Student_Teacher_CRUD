from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import StudentForm, TeacherForm
from .models import Student, Teacher

def dashboard(request):
    context = {
        "student_count": Student.objects.count(),
        "teacher_count": Teacher.objects.count(),
        "recent_students": Student.objects.all()[:5],
        "recent_teachers": Teacher.objects.all()[:5],
    }
    return render(request, "records/dashboard.html", context)

def student_list(request):
    q = request.GET.get("q", "").strip()
    students = Student.objects.all()
    if q:
        students = students.filter(
            Q(student_id__icontains=q) | Q(first_name__icontains=q) |
            Q(last_name__icontains=q) | Q(email__icontains=q) | Q(course__icontains=q)
        )
    return render(request, "records/student_list.html", {"students": students, "q": q})

def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student record added successfully.")
        return redirect("student_list")
    return render(request, "records/form.html", {"form": form, "heading": "Add student", "section": "Students"})

def student_update(request, pk):
    obj = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Student record updated.")
        return redirect("student_list")
    return render(request, "records/form.html", {"form": form, "heading": "Edit student", "section": "Students"})

def student_delete(request, pk):
    obj = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Student record deleted.")
        return redirect("student_list")
    return render(request, "records/confirm_delete.html", {"object": obj, "section": "Students", "cancel_url": "student_list"})

def teacher_list(request):
    q = request.GET.get("q", "").strip()
    teachers = Teacher.objects.all()
    if q:
        teachers = teachers.filter(
            Q(teacher_id__icontains=q) | Q(name__icontains=q) |
            Q(email__icontains=q) | Q(department__icontains=q) |
            Q(specialization__icontains=q)
        )
    return render(request, "records/teacher_list.html", {"teachers": teachers, "q": q})

def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher record added successfully.")
        return redirect("teacher_list")
    return render(request, "records/form.html", {"form": form, "heading": "Add teacher", "section": "Teachers"})

def teacher_update(request, pk):
    obj = get_object_or_404(Teacher, pk=pk)
    form = TeacherForm(request.POST or None, instance=obj)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Teacher record updated.")
        return redirect("teacher_list")
    return render(request, "records/form.html", {"form": form, "heading": "Edit teacher", "section": "Teachers"})

def teacher_delete(request, pk):
    obj = get_object_or_404(Teacher, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Teacher record deleted.")
        return redirect("teacher_list")
    return render(request, "records/confirm_delete.html", {"object": obj, "section": "Teachers", "cancel_url": "teacher_list"})
