from django.shortcuts import render
from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AllowAnyAPIView, AuthenticatedAPIView
from survey.models import Survey
from survey.serializers import SurveySerializer


# Create your views here.
class SurveyListView(AllowAnyAPIView):
    def get(self, request):
        data = Survey.objects.all()
        data = SurveySerializer(data, many=True).data
        return Response(data, status=status.HTTP_200_OK)


class SurveyCreateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def post(self, request):
        serializer = SurveySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SurveyUpdateView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def patch(self, request, survey_id):
        try:
            survey = Survey.objects.get(id=survey_id)
        except Survey.DoesNotExist:
            return Response(
                {"error": "survey not found."}, status=status.HTTP_404_NOT_FOUND
            )

        serializer = SurveySerializer(survey, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SurveyIncreaseView(AllowAnyAPIView):
    def patch(self, request, survey_id):
        try:
            survey = Survey.objects.get(id=survey_id)
        except Survey.DoesNotExist:
            return Response(
                {"error": "Survey not found."}, status=status.HTTP_404_NOT_FOUND
            )
        survey.count += 1

        serializer = SurveySerializer(
            survey, data={"count": survey.count}, partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SurveyDeleteView(AuthenticatedAPIView):
    def delete(self, request, survey_id):
        try:
            survey = Survey.objects.get(id=survey_id)
        except Survey.DoesNotExist:
            return Response(
                {"error": "survey not found."}, status=status.HTTP_404_NOT_FOUND
            )

        data = {"is_deleted": True}

        serializer = SurveySerializer(survey, data=data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SurveyDeletedListView(AuthenticatedAPIView):
    def get(self, request):
        data = Survey.deleted.all()
        serializer = SurveySerializer(data, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class SurveyRecoverView(AllowAnyAPIView):
    def patch(self, request, survey_id):
        try:
            survey = Survey.deleted.get(id=survey_id)
        except Survey.DoesNotExist:
            return Response(
                {"error": "survey not found."}, status=status.HTTP_404_NOT_FOUND
            )

        data = {"is_deleted": False}

        serializer = SurveySerializer(survey, data=data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
