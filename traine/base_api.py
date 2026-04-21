import json
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.core.exceptions import ObjectDoesNotExist
from .models import UserToken

@method_decorator(csrf_exempt, name='dispatch')
class GenericAPIView(View):
    model = None
    serializer_class = None

    def get_queryset(self):
        return self.model.objects.all()

    def get_serializer(self, *args, **kwargs):
        serializer_class = self.get_serializer_class()
        return serializer_class(*args, **kwargs)

    def get_serializer_class(self):
        return self.serializer_class

    def get(self, request, pk=None, *args, **kwargs):
        if pk:
            try:
                obj = self.model.objects.get(pk=pk)
                serializer = self.get_serializer(instance=obj)
                return JsonResponse(serializer.data)
            except ObjectDoesNotExist:
                return JsonResponse({'error': 'Not found'}, status=404)
        
        queryset = self.get_queryset()
        serializer = self.get_serializer(instance=queryset, many=True)
        return JsonResponse(serializer.data, safe=False)

    def post(self, request, *args, **kwargs):
        try:
            body = json.loads(request.body)
            serializer = self.get_serializer(data=body)
            if serializer.is_valid():
                obj = serializer.save()
                return JsonResponse(serializer.to_representation(obj), status=201)
            return JsonResponse({'error': 'Invalid data'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    def put(self, request, pk, *args, **kwargs):
        try:
            obj = self.model.objects.get(pk=pk)
            body = json.loads(request.body)
            serializer = self.get_serializer(instance=obj, data=body)
            if serializer.is_valid():
                obj = serializer.save()
                return JsonResponse(serializer.to_representation(obj))
            return JsonResponse({'error': 'Invalid data'}, status=400)
        except ObjectDoesNotExist:
            return JsonResponse({'error': 'Not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    def delete(self, request, pk, *args, **kwargs):
        try:
            obj = self.model.objects.get(pk=pk)
            obj.delete()
            return JsonResponse({}, status=204) # 204 should have no body
        except ObjectDoesNotExist:
            return JsonResponse({'error': 'Not found'}, status=404)
