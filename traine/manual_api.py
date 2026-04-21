from .base_api import GenericAPIView
from .models import Trainee, UserToken
from .manual_serializers import TraineeManualSerializer
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
import json
from django.http import JsonResponse

class TraineeManualAPI(GenericAPIView):
    model = Trainee
    serializer_class = TraineeManualSerializer

class LoginView(GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            user = authenticate(username=username, password=password)
            if user:
                token, created = UserToken.objects.get_or_create(user=user)
                return JsonResponse({'token': token.key})
            return JsonResponse({'error': 'Invalid credentials'}, status=401)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

class SignupView(GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')
            email = data.get('email', '')
            
            if User.objects.filter(username=username).exists():
                return JsonResponse({'error': 'Username already exists'}, status=400)
            
            user = User.objects.create_user(username=username, password=password, email=email)
            token = UserToken.objects.create(user=user)
            return JsonResponse({
                'message': 'User created successfully',
                'token': token.key
            }, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
