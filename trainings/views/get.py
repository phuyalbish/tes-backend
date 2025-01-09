from rest_framework import filters
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound
from trainings.serializers import TrainingSerializer, TrainingImageSerializer, TrainingSyllabusSerializer, TrainingFAQSerializer
from trainings.models import Trainings, TrainingImages, TrainingSyllabus, TrainingFAQ
from core.permissions import  GenericsAllowAnyAPIView, AllowAnyAPIView, GenericsAuthenticatedAPIView

class TrainingDetailView(AllowAnyAPIView):
    def get(self, request, training_slug):
        try:
            data = Trainings.objects.get(slug=training_slug)
            serializer = TrainingSerializer(data, many=False)
        except:
            return Response({"detail" : "No Training Found"}, status=404)
        return Response(serializer.data)




class TrainingAllListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name',)
    def get_queryset(self):
        return Trainings.objects.all()
    
          
class TrainingShownListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name',)
    def get_queryset(self):
        return Trainings.shown.all()
    
class TrainingProductCategoryListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name',)
    def get_queryset(self):
        return Trainings.shown.all()

    

class TrainingHiddenListView(GenericsAuthenticatedAPIView):
    serializer_class = TrainingSerializer
    filter_backends = (filters.SearchFilter,)
    search_fields = ('name',)
    def get_queryset(self):
        return Trainings.hidden.all()
    



class TrainingImageListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingImageSerializer

    def get_queryset(self):
        training_slug = self.kwargs.get('training_slug')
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
        training_slug = self.kwargs.get('training_slug')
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
        training_slug = self.kwargs.get('training_slug')
        try:
            search_training = Trainings.objects.get(slug=training_slug)
        except Trainings.DoesNotExist:
            raise NotFound({"detail": "Training not found"})
        return TrainingSyllabus.objects.filter(training=search_training).order_by('id')


class TrainingSimilarLevelListView(GenericsAllowAnyAPIView):
    serializer_class = TrainingSerializer
    def get_queryset(self):
        training_slug = self.kwargs.get('training_slug')
        try:
            search_training = Trainings.objects.get(slug=training_slug)
        except Trainings.DoesNotExist:
            return NotFound({"detail" : "No Training Found"})
        return (
            Trainings.objects
            .filter(level=search_training.level)
            .exclude(pk=search_training.pk)
            .order_by('-created_at')[:4]
        )