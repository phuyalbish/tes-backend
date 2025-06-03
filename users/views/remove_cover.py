import os

from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.exceptions import PermissionDenied
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from users.models import Users


class CoverImageRemoveView(AuthenticatedAPIView):
    def delete(self, request, pk):
        user = get_object_or_404(Users, pk=pk)
        try:
            user = Users.objects.get(pk=pk)
        except Users.DoesNotExist:
            return Response({"msg": "User not found"}, status=status.HTTP_404_NOT_FOUND)

        try:
            if user.image and user.image != "default/cover.jpeg":
                current_image_path = user.image.path
                if os.path.exists(current_image_path):
                    os.remove(current_image_path)
                user.image = "default/cover.jpeg"
                user.save()
                return Response(
                    {"message": "Cover image deleted and updated successfully."},
                    status=status.HTTP_204_NO_CONTENT,
                )
            else:
                if not user.image:
                    user.image = "default/cover.jpeg"
                    user.save()
                    return Response(
                        {
                            "message": "User does not have a cover image. Therefore added default image"
                        },
                        status=status.HTTP_404_NOT_FOUND,
                    )
                else:
                    return Response(
                        {"message": "User already has default cover image."},
                        status=status.HTTP_404_NOT_FOUND,
                    )
        except Exception as e:
            return Response(
                {"error": f"Error deleting cover image: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )
