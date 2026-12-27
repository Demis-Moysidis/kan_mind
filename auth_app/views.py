from django.contrib.auth import authenticate
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.authtoken.views import ObtainAuthToken

from .serializers import RegistrationSerializer


class RegistrationView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)

        data = {}
        if serializer.is_valid():
            saved_account = serializer.save()
            token, created = Token.objects.get_or_create(user=saved_account)
            data = {
                'user_id': saved_account.id,
                'token': token.key,
                'fullname': saved_account.profile.fullname,
                'email': saved_account.email
            }
        else:
            data = serializer.errors

        return Response(data)
    

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email', '').lower()
        password = request.data.get('password', '')

        user = authenticate(username=email, password=password)

        data = {}
        if user is not None:
            token, created = Token.objects.get_or_create(user=user)
            data = {
                'user_id': user.id,
                'token': token.key,
                'fullname': user.profile.fullname if hasattr(user, 'profile') else '',
                'email': user.email
            }
        else:
            data = {'error': 'Invalid email or password'}

        return Response(data)