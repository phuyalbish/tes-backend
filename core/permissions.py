from rest_framework import filters, generics
from rest_framework.permissions import (AllowAny, BasePermission,
                                        IsAuthenticated)
from rest_framework.views import APIView

from core.views import StandardPagination


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_staff


class IsSuperAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_superuser


class AdminAPIView(APIView):
    permission_classes = [IsAdmin, IsAuthenticated]


class SuperAPIView(APIView):
    permission_classes = [IsSuperAdmin, IsAuthenticated]


class SuperAdminAPIView(APIView):
    permission_classes = [IsSuperAdmin | IsAdmin, IsAuthenticated]


class AllowAnyAPIView(APIView):
    permission_classes = [AllowAny]


class AuthenticatedAPIView(APIView):
    permission_classes = [IsAuthenticated]


class GenericsAuthenticatedAPIView(generics.ListAPIView):
    pagination_class = StandardPagination
    permission_classes = [IsAuthenticated]


class GenericsAdminAPIView(generics.ListAPIView):
    pagination_class = StandardPagination
    permission_classes = [IsAdmin, IsAuthenticated]


class GenericsSuperAdminAPIView(generics.ListAPIView):
    pagination_class = StandardPagination
    permission_classes = [IsSuperAdmin | IsAdmin, IsAuthenticated]


class GenericsSuperAPIView(generics.ListAPIView):
    pagination_class = StandardPagination
    permission_classes = [IsSuperAdmin, IsAuthenticated]


class GenericsAllowAnyAPIView(generics.ListAPIView):
    pagination_class = StandardPagination
    permission_classes = [AllowAny]
