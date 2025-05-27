from django.db import models
from django.utils import timezone
from core.models import BaseModel
from certifications.manager import CertificationManager
from students.models import Students
from trainings.models import Trainings
from utils.save_image import save_to_certification_media


class Certifications(BaseModel):
    certificate_id = models.CharField(
        max_length=40, unique=True, blank=False, null=False
    )
    student = models.ForeignKey(
        Students,
        on_delete=models.SET_NULL,
        null=True,
        related_name="certification_student",
    )
    training = models.ForeignKey(
        Trainings,
        on_delete=models.SET_NULL,
        null=True,
        related_name="certification_training",
    )
    starting_at = models.DateTimeField(default=timezone.now)
    ending_at = models.DateTimeField(default=timezone.now)


    certified_at = models.DateTimeField(default=timezone.now)

    objects = CertificationManager()

    class Meta:
        db_table = "certifications"

    def __str__(self):
        return f"{self.id}: {self.student.name}"
