from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Student, Result
from .forms import StudentForm, ResultForm


def home(request):
    return redirect('result_list')


def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f"Student '{form.cleaned_data['name']}' added successfully!")
            return redirect('add_student')
    else:
        form = StudentForm()
    return render(request, 'results/add_student.html', {'form': form})


def add_result(request):
    if request.method == 'POST':
        form = ResultForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Result added successfully!")
            return redirect('add_result')
    else:
        form = ResultForm()
    return render(request, 'results/add_result.html', {'form': form})


def result_list(request):
    query = request.GET.get('q', '').strip()
    results = Result.objects.select_related('student').all().order_by('student__name', 'subject')

    if query:
        results = (
            Result.objects.select_related('student')
            .filter(student__name__icontains=query) |
            Result.objects.select_related('student')
            .filter(student__roll_number__icontains=query)
        ).order_by('student__name', 'subject')

    results = list(results)
    context = {
        'results': results,
        'query': query,
        'total': len(results),
        'pass_count': sum(1 for r in results if r.grade == 'Pass'),
        'fail_count': sum(1 for r in results if r.grade == 'Fail'),
    }
    return render(request, 'results/result_list.html', context)