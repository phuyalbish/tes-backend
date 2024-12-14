from rest_framework import serializers
from trainings.models import Trainings, TrainingImages



class TrainingImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainingImages
        fields = '__all__'

class TrainingSerializer(serializers.ModelSerializer):
    training_images = TrainingImageSerializer(many=True, read_only=True)
    class Meta:
        model = Trainings
        fields = '__all__'
