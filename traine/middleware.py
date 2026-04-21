from django.http import JsonResponse
from .models import UserToken

class APIAuthenticationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Only apply to API paths
        if request.path.startswith('/api/'):
            # Manual Authentication Check
            auth_header = request.headers.get('Authorization')
            if auth_header and auth_header.startswith('Token '):
                token_key = auth_header.split(' ')[1]
                try:
                    token = UserToken.objects.get(key=token_key)
                    request.user = token.user
                except UserToken.DoesNotExist:
                    pass

            # IsAuthenticatedOrReadOnly logic
            # Unsafe methods (POST, PUT, DELETE, etc) require authentication
            unsafe_methods = ['POST', 'PUT', 'PATCH', 'DELETE']
            if request.method in unsafe_methods:
                if not request.user.is_authenticated:
                    # Skip check for login endpoint
                    if not request.path.endswith('/login/'):
                        return JsonResponse(
                            {'error': 'Authentication credentials were not provided (IsAuthenticatedOrReadOnly).'}, 
                            status=401
                        )

        response = self.get_response(request)
        return response
