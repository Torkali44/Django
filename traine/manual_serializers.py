from .base_serializer import BaseSerializer
from .models import Trainee

class TraineeManualSerializer(BaseSerializer):
    class Meta:
        model = Trainee
