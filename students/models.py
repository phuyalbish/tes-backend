from django.db import models
from django.utils import timezone

from core.models import BaseModel
from students.manager import (AllStudentManager, HiddenStudentManager,
                              NotVerifiedStudentManager, ShownStudentManager,
                              VerifiedStudentManager)
from trainings.models import Trainings
from utils.save_image import save_to_student_media


class Students(BaseModel):
    GENDER_CHOICES = (
        ("Male", "Male"),
        ("Female", "Female"),
    )

    name = models.CharField(max_length=100, blank=False, null=False)
    email = models.CharField(max_length=100, blank=False, null=False)
    phone = models.BigIntegerField(blank=False, null=False)
    gender = models.CharField(max_length=6, choices=GENDER_CHOICES, default="Male")
    qualifications = models.CharField(max_length=100, blank=True, null=True)
    education = models.CharField(max_length=100, blank=True, null=True)
    bio = models.CharField(max_length=1000, blank=True, null=True)
    profile_img = models.ImageField(
        upload_to=save_to_student_media,
        null=True,
        blank=True,
        default="/default/default_image.png",
    )
    is_hidden = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    testimonial_heading = models.CharField(max_length=200, blank=True, null=True)
    testimonial_body = models.CharField(max_length=500, blank=True, null=True)
    created_by = models.IntegerField(null=True)
    created_at = models.DateTimeField(default=timezone.now)
    modified_by = models.IntegerField(null=True)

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
