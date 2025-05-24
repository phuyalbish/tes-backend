from rest_framework import serializers

from trainings.models import (TrainingFAQ, TrainingImages, Trainings,
                              TrainingSyllabus)


class TrainingImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainingImages
        fields = "__all__"


class TrainingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trainings
        fields = "__all__"


class TrainingSearchSerializer(serializers.ModelSerializer):
    type = serializers.SerializerMethodField()

    class Meta:
        model = Trainings
        fields = ["id", "name", "slug", "description", "main_img", "type"]

    def get_type(self, obj):
        return "Training"


class TrainingSyllabusSerializer(serializers.ModelSerializer):
    subheadings = serializers.SerializerMethodField()

    class Meta:
        model = TrainingSyllabus
        fields = [
            "id",
            "title",
            "description",
            "parent",
            "subheadings",
            "training",
            "hours",
        ]

    def get_subheadings(self, obj):
        subheadings = obj.subheadings.all()
        return TrainingSyllabusSerializer(subheadings, many=True).data


class TrainingFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = TrainingFAQ
        fields = "__all__"
