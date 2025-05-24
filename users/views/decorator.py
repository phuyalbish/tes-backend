from rest_framework import status
from rest_framework.response import Response

from users.models import Users
from users.serializers import UserSerializer


class StaffEnableDisableDecorator:
    def __call__(self, func):
        def wrapper(instance, request, user_id):
            try:
                user = Users.staff.get(id=user_id)
            except Users.DoesNotExist:
                return Response(
                    {"msg": "User not found"}, status=status.HTTP_404_NOT_FOUND
                )
            toggledata = func(instance, request, user_id)
            serializer = UserSerializer(instance=user, data=toggledata, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return wrapper


class AdminEnableDisableDecorator:
    def __call__(self, func):
        def wrapper(instance, request, user_id):
            try:
                user = Users.admin.get(id=user_id)
            except Users.DoesNotExist:
                return Response(
                    {"msg": "User not found"}, status=status.HTTP_404_NOT_FOUND
                )
            toggledata = func(instance, request, user_id)
            serializer = UserSerializer(instance=user, data=toggledata, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        return wrapper
