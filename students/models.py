from django.db import models

from core.models import BaseModel
from students.manager import (AllStudentManager, HiddenStudentManager,
                              NotVerifiedStudentManager, ShownStudentManager,
                              VerifiedStudentManager)
from trainings.models import Trainings
from cloudinary.uploader import destroy
from core.mixins import CloudinaryImageProcessingMixin


class Students(CloudinaryImageProcessingMixin, BaseModel):
    GENDER_CHOICES = (
        ("Male", "Male"),
        ("Female", "Female"),
    )

    name = models.CharField(max_length=100, blank=False, null=False)
    email = models.CharField(max_length=100, blank=False, null=False)
    phone = models.BigIntegerField(blank=False, null=False)
    gender = models.CharField(max_length=6, choices=GENDER_CHOICES, default="Male")
    qualifications_or_education = models.CharField(max_length=100, blank=True, null=True)
    is_hidden = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    testimonial_heading = models.CharField(max_length=200, blank=True, null=True)
    testimonial_body = models.CharField(max_length=500, blank=True, null=True)

    trainings = models.ManyToManyField(Trainings, related_name="students", blank=True)

    objects = AllStudentManager()
    hidden = HiddenStudentManager()
    verified = VerifiedStudentManager()
    not_verified = NotVerifiedStudentManager()
    shown = ShownStudentManager()

    class Meta:
        db_table = "students"

    def __str__(self):
        return f"{self.id}: {self.name}"

    def delete(self, *args, **kwargs):
        if self.image:
            destroy(self.image.public_id)
        super().delete(*args, **kwargs)
