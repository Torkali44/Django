from django.db import models

class Trainee(models.Model):
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    email = models.EmailField(unique=True)
    image = models.ImageField(upload_to='trainees/images/', null=True, blank=True)
    course = models.ForeignKey('course.Course', on_delete=models.SET_NULL, null=True, blank=True, related_name='trainees')
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'trainees_trainee'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
