from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializer import RegisterSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
from .tokens import MyTokenSerializer

class LoginView(TokenObtainPairView):
    serializer_class = MyTokenSerializer


class RegisterView(APIView):
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User registered"}, status=201)
        return Response(serializer.errors, status=400)
