from django.contrib import admin
from .models import Trainee

@admin.register(Trainee)
class TraineeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'course', 'enrolled_at')
    list_filter = ('course',)
    search_fields = ('first_name', 'last_name', 'email')
