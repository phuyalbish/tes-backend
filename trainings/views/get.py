from random import shuffle

from django.db.models import Q
from django.utils import timezone
from rest_framework import filters, status
from rest_framework.exceptions import NotFound
from rest_framework.response import Response
from rest_framework.views import APIView

from core.permissions import (AllowAnyAPIView, GenericsAllowAnyAPIView,
                              GenericsAuthenticatedAPIView)
from products.models import Products
from products.serializers import ProductSearchSerializer
from trainings.models import (TrainingFAQ, TrainingImages, Trainings,
                              TrainingSyllabus)
from trainings.serializers import (TrainingFAQSerializer,
                                   TrainingImageSerializer,
                                   TrainingSearchSerializer,
                                   TrainingSerializer,
                                   TrainingSyllabusSerializer)


class TrainingDetailView(AllowAnyAPIView):
    def get(self, request, training_slug):
        try:
            data = Trainings.objects.get(slug=training_slug)
            serializer = TrainingSerializer(data, many=False)
        except:
            return Response({"detail": "No Training Found"}, status=404)
        return Response(serializer.data)


class TrainingIDView(AllowAnyAPIView):
    def get(self, request, training_slug):
        try:
            data = Trainings.objects.get(slug=training_slug)
            serializer = TrainingSerializer(data, many=False)
        except:
            return Response({"detail": "No Training Found"}, status=404)
        return Response(serializer.data["id"])


class UpcomingTrainingView(AllowAnyAPIView):
    def get(self, request):
        try:
            now = timezone.now()
            data = Trainings.objects.filter(start_date__gt=now)
            serializer = TrainingSerializer(data, many=True)
        except Exception as e:
            print(e)
            return Response(status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        return Response(data=serializer.data, status=status.HTTP_200_OK)


class SearchListView(APIView):

    def get(self, request, search_name):
        # First filter: Get Trainings and Products where name starts with the search term
        trainings_results_start = Trainings.objects.filter(
            Q(name__istartswith=search_name)
        )
        products_results_start = Products.objects.filter(
            Q(name__istartswith=search_name)
        )

        trainings_results_contain = Trainings.objects.filter(
            Q(name__icontains=search_name)
        ).exclude(id__in=trainings_results_start.values("id"))

        products_results_contain = Products.objects.filter(
            Q(name__icontains=search_name)
        ).exclude(id__in=products_results_start.values("id"))

        training_serializer_start = TrainingSearchSerializer(
            trainings_results_start, many=True
        )
        product_serializer_start = ProductSearchSerializer(
            products_results_start, many=True
        )

        training_serializer_contain = TrainingSearchSerializer(
            trainings_results_contain, many=True
        )
        product_serializer_contain = ProductSearchSerializer(
            products_results_contain, many=True
        )

        result_start = training_serializer_start.data + product_serializer_start.data
        result_contain = (
            training_serializer_contain.data + product_serializer_contain.data
        )
        shuffle(result_start)
        shuffle(result_contain)

        all_results = result_start + result_contain

        # Return the mixed results as a response
        return Response(all_results, status=status.HTTP_200_OK)


class UpcomingTrainingView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSerializer

    def get_queryset(self):
        now = timezone.now()
        return Trainings.objects.filter(start_date__gt=now)


class TrainingLevelView(AllowAnyAPIView):
    def get(self, request):
        return Response(Trainings.get_levels().keys(), status=status.HTTP_200_OK)

    # pass


class TrainingFilterLevelView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSerializer

    def get_queryset(self):
        level = self.request.query_params.get("levels", None)
        level = [level.strip() for level in level.split(",")]
        if level:
            return Trainings.objects.filter(level__in=level)
        return Trainings.objects.all()


class TrainingAllListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ("name",)

    def get_queryset(self):
        return Trainings.objects.all()


class TrainingShownListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ("name",)

    def get_queryset(self):
        return Trainings.shown.all()


class TrainingProductCategoryListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ("name",)

    def get_queryset(self):
        return Trainings.shown.all()


class TrainingHiddenListView(GenericsAuthenticatedAPIView):
    serializer_class = TrainingSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ("name",)

    def get_queryset(self):
        return Trainings.hidden.all()


class TrainingImageListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingImageSerializer

    def get_queryset(self):
        training_slug = self.kwargs.get("training_slug")
        try:
            # Fetch the training object by slug
            search_training = Trainings.objects.get(slug=training_slug)
        except Trainings.DoesNotExist:
            raise NotFound({"detail": "No Training Images Found"})

        # Return the queryset of related images
        return TrainingImages.objects.filter(training=search_training.id)


class TrainingFAQListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingFAQSerializer

    def get_queryset(self):
        training_slug = self.kwargs.get("training_slug")
        try:
            # Fetch the training object by slug
            search_training = Trainings.objects.get(slug=training_slug)
        except Trainings.DoesNotExist:
            raise NotFound({"detail": "No Training FAQs Found"})

        # Return the queryset of related faqs
        return TrainingFAQ.objects.filter(training=search_training.id)


class TrainingSyllabusListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSyllabusSerializer

    def get_queryset(self):
        training_slug = self.kwargs.get("training_slug")
        try:
            search_training = Trainings.objects.get(slug=training_slug)
        except Trainings.DoesNotExist:
            raise NotFound({"detail": "Training not found"})
        return TrainingSyllabus.objects.filter(training=search_training).order_by("id")


class TrainingSimilarLevelListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSerializer

    def get_queryset(self):
        training_slug = self.kwargs.get("training_slug")
        try:
            search_training = Trainings.objects.get(slug=training_slug)
        except Trainings.DoesNotExist:
            return NotFound({"detail": "No Training Found"})
        return (
            Trainings.objects.filter(level=search_training.level)
            .exclude(pk=search_training.pk)
            .order_by("-created_at")[:4]
        )
