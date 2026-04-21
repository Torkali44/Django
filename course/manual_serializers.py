from traine.base_serializer import BaseSerializer
from .models import Course

class CourseManualSerializer(BaseSerializer):
    class Meta:
        model = Course
