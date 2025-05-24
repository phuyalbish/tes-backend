from rest_framework import filters
from rest_framework.response import Response

from core.permissions import (AllowAnyAPIView, GenericsAllowAnyAPIView,
                              GenericsAuthenticatedAPIView)
from students.models import Students
from students.serializers import StudentSerializer


class StudentDetailView(AllowAnyAPIView):
    def get(self, request, student_id):
        try:
            data = Students.objects.get(pk=student_id)
            serializer = StudentSerializer(data, many=False)
        except:
            return Response({"detail": "No Student Found"}, status=404)
        return Response(serializer.data)


class StudentAllListView(GenericsAllowAnyAPIView):
    serializer_class = StudentSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = "name"

    def get_queryset(self):
        return Students.objects.all()


class StudentShownListView(GenericsAllowAnyAPIView):
    serializer_class = StudentSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = "name"

    def get_queryset(self):
        return Students.shown.all()


class StudentHiddenListView(GenericsAuthenticatedAPIView):
    serializer_class = StudentSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = "name"

    def get_queryset(self):
        return Students.hidden.all()


class StudentVerifiedListView(GenericsAuthenticatedAPIView):
    serializer_class = StudentSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = "name"

    def get_queryset(self):
        return Students.verified.all()


class StudentNotVerifiedListView(GenericsAuthenticatedAPIView):
    serializer_class = StudentSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = "name"

    def get_queryset(self):
        return Students.not_verified.all()
