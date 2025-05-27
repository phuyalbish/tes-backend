from django.db import models
from django.utils import timezone
from core.models import BaseModel
from certifications.manager import CertificationManager
from django.core.exceptions import ValidationError
from students.models import Students
from trainings.models import Trainings
from utils.save_image import save_to_certification_media

import string
import random

def generate_short_id(length=8):
    characters = string.ascii_uppercase + string.digits
    return ''.join(random.choices(characters, k=length))

class Certifications(BaseModel):
    id = models.CharField(primary_key=True, 
        max_length=10, unique=True, blank=False, null=False, editable=False
    )
    certificate_img = models.ImageField(
        upload_to=save_to_certification_media,
        null=True,
        blank=True,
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
    starting_at = models.DateField(default=timezone.localdate)
    ending_at = models.DateField(default=timezone.localdate)
    certified_at = models.DateField(default=timezone.localdate)

    objects = CertificationManager()

    class Meta:
        db_table = "certifications"
        # unique_together = ('student', 'training')

    def __str__(self):
        return f"{self.id}: {self.student.name}"
    

    def clean(self):
        if Certifications.objects.filter(student=self.student, training=self.training).exclude(pk=self.pk).exists():
            raise ValidationError("This student is already certified for the selected training.")
        
    def save(self, *args, **kwargs):
        self.full_clean()
        if not self.id:
            while True:
                short_id = generate_short_id()
                if not Certifications.objects.filter(id=short_id).exists():
                    self.id = short_id
                    break
        super().save(*args, **kwargs)