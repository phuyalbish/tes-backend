from rest_framework import serializers

from .models import Certifications


class CertificationSerializer(serializers.ModelSerializer):
    trainings = serializers.SerializerMethodField()
    students = serializers.SerializerMethodField()

    class Meta:
        model = Certifications
        fields = "__all__"

    def get_trainings(self, obj):
        if obj.training:
            return {"name": obj.training.name, "duration": obj.training.duration, "key_topics": obj.training.key_topics}
        return None

    def get_students(self, obj):
        if obj.student:
            return {
                "name": obj.student.name,
                "gender": obj.student.gender,
                "profile": (
                    obj.student.profile_img.url if obj.student.profile_img else None
                ),
            }
        return None
