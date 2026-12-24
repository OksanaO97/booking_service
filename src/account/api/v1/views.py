import time
from django.core.cache import caches
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response


redis_cache = caches['redis']
class JWTLogoutView(APIView):

    def post(self, request):
        if not request.auth or not hasattr(request.auth, 'get'):
           return Response(
               {"detail": "Действующий JWT-токен не передан."},
                status=status.HTTP_400_BAD_REQUEST,
           )
        jti = request.auth.get('jti')
        exp = request.auth.get('exp')

        remaining_time = max(int(exp - time.time()), 1)

        redis_cache.set(f'blacklist_{jti}', '1', timeout=remaining_time)

        return Response(
            {"detail": "Токен успешно добавлен в Black List в Redis"},
            status=status.HTTP_200_OK,
        )
