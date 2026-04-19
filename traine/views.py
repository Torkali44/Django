from django.shortcuts import get_object_or_404, redirect, render
from .forms import TraineeForm
from .models import Trainee

def trainee_list(request):
    trainees = Trainee.objects.select_related('course').all()
    return render(request, 'trainees/list.html', {'trainees': trainees, 'title': 'ITIAN Trainee List'})

def trainee_detail(request, pk):
    trainee = get_object_or_404(Trainee, pk=pk)
    return render(request, 'trainees/detail.html', {'trainee': trainee, 'title': 'Trainee Detail'})

def trainee_add(request):
    form = TraineeForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('traine:trainee_list')
    return render(request, 'trainees/add.html', {'form': form, 'title': 'Add Trainee'})

def trainee_update(request, pk):
    trainee = get_object_or_404(Trainee, pk=pk)
    form = TraineeForm(request.POST or None, instance=trainee)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('traine:trainee_detail', pk=trainee.pk)
    return render(request, 'trainees/update.html', {'form': form, 'trainee': trainee, 'title': 'Update Trainee'})

def trainee_delete(request, pk):
    trainee = get_object_or_404(Trainee, pk=pk)
    if request.method == 'POST':
        trainee.delete()
        return redirect('traine:trainee_list')
    return render(request, 'trainees/delete.html', {'trainee': trainee, 'title': 'Delete Trainee'})
