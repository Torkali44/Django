from traine.base_api import GenericAPIView
from .models import Course
from .manual_serializers import CourseManualSerializer

class CourseAPIView(GenericAPIView):
    model = Course
    serializer_class = CourseManualSerializer
