from rest_framework import filters
from rest_framework.response import Response
from trainings.serializers import TrainingSerializer, TrainingImageSerializer
from trainings.models import Trainings, TrainingImages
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
    



class TrainingImageListView(AllowAnyAPIView):
   def get(self, request, training_id):
        try:
            data = TrainingImages.objects.get(training=training_id)
            serializer = TrainingImageSerializer(data)
        except:
            return Response({"detail" : "No Training Images Found"}, status=404)
        return Response(serializer.data)
   

   
class TrainingSimilarLevelListView(AllowAnyAPIView):
    def get(self, request, level_name, training_id):
        trainings = Trainings.objects.filter(level=level_name).exclude(id=training_id).order_by('-created_at')[:5]
        
        if not trainings.exists():
            return Response({"detail": "No Similar Training Found"}, status=404)
        
        serializer = TrainingSerializer(trainings, many=True)
        return Response(serializer.data)