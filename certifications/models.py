from django.db import models
from django.utils import timezone
from utils.save_image import save_to_certification_media
from certifications.manager import CertificationManager
from students.models import Students
from trainings.models import Trainings


class Certifications(models.Model):
    certification_img = models.ImageField(upload_to=save_to_certification_media, null=True, blank=True, default='/default/default_image.png')
    student = models.ForeignKey(Students, on_delete=models.SET_NULL, null=True, related_name="certification_student")
    training = models.ForeignKey(Trainings, on_delete=models.SET_NULL, null=True, related_name="certification_training")
    created_by = models.IntegerField(null=True)
    created_at = models.DateTimeField(default=timezone.now)
    modified_by = models.IntegerField(null=True)

    objects = CertificationManager()

    class Meta:
        db_table = "certifications"

    def __str__(self):
        return f"{self.id}: {self.name}"