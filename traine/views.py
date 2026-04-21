from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import TraineeForm
from .models import Trainee

def trainee_list(request):
    trainees = Trainee.objects.select_related('course').all()
    return render(request, 'trainees/list.html', {'trainees': trainees, 'title': 'ITIAN Trainee List'})

def trainee_detail(request, pk):
    trainee = get_object_or_404(Trainee, pk=pk)
    return render(request, 'trainees/traineedetail.html', {'trainee': trainee, 'title': 'Trainee Detail'})

class TraineeCreateView(LoginRequiredMixin, CreateView):
    model = Trainee
    form_class = TraineeForm
    template_name = 'trainees/addtrainee.html'
    success_url = reverse_lazy('traine:trainee_list')
    extra_context = {'title': 'Add Trainee'}

class TraineeUpdateView(LoginRequiredMixin, UpdateView):
    model = Trainee
    form_class = TraineeForm
    template_name = 'trainees/update.html'
    extra_context = {'title': 'Update Trainee'}
    
    def get_success_url(self):
        return reverse_lazy('traine:trainee_detail', kwargs={'pk': self.object.pk})

class TraineeDeleteView(LoginRequiredMixin, DeleteView):
    model = Trainee
    template_name = 'trainees/delete.html'
    success_url = reverse_lazy('traine:trainee_list')
    extra_context = {'title': 'Delete Trainee'}

