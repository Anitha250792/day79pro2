
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Student
from .forms import StudentForm

def is_ajax(request):
    return request.headers.get('x-requested-with') == 'XMLHttpRequest'

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})

def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if is_ajax(request):
        return render(request, 'students/partials/student_detail_modal.html', {'student': student})
    return render(request, 'students/student_detail.html', {'student': student})

def student_create(request):
    form = StudentForm(request.POST or None)
    if request.method == 'POST':
        print(form.errors)  # 👈 add this
        if form.is_valid():
            form.save()
            return redirect('student_list')
    return render(request, 'students/student_form.html', {'form': form})

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=student)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('student_list')

    if is_ajax(request):
        return render(request, 'students/partials/student_form_modal.html', {'form': form})
    return render(request, 'students/student_form.html', {'form': form})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    if is_ajax(request):
        return render(request, 'students/partials/student_confirm_delete_modal.html', {'student': student})
    return render(request, 'students/student_confirm_delete.html', {'student': student})
