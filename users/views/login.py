from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from core.permissions import APIView
from users.models import Users
from users.serializers import UserSerializer


class LoginView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response(
                {"msg": "Both username and password field are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user = Users.objects.get(username=username)
        if user == None:
            return Response(
                {"msg": "User doesn't exist"}, status=status.HTTP_401_UNAUTHORIZED
            )

        if not user.check_password(password):
            return Response(
                {"msg": "Wrong Password"}, status=status.HTTP_401_UNAUTHORIZED
            )

        serializer = UserSerializer(user)
        token = RefreshToken.for_user(user)

        return Response(
            {
                "refresh_token": str(token),
                "access_token": str(token.access_token),
                "user": serializer.data,
            }
        )
