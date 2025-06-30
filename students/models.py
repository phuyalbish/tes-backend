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

    PROVIENCE_CHOICES = (
        ("Provience 1", "Provience 1"),
        ("Provience 2", "Provience 2"),
        ("Provience 3", "Provience 3"),
        ("Provience 4", "Provience 4"),
        ("Provience 5", "Provience 5"),
        ("Provience 6", "Provience 6"),
        ("Provience 7", "Provience 7"),
    )
    name = models.CharField(max_length=100, blank=False, null=False)
    gurdains_name = models.CharField(max_length=100, blank=False, null=False)
    email = models.CharField(max_length=100, blank=False, null=False)
    phone = models.BigIntegerField(blank=False, null=False)
    gender = models.CharField(max_length=6, choices=GENDER_CHOICES, default="Male")
    qualifications_or_education = models.CharField(max_length=100, blank=True, null=True)
    date_of_birth = models.DateField(auto_now_add=True, null=True, blank=True)
    permanent_adress_provience = models.CharField(max_length=25, choices=PROVIENCE_CHOICES, default="Provience 1")
    permanent_adress_municipality = models.CharField(max_length=100, blank=True, null=True)
    permanent_adress_district = models.CharField(max_length=100, blank=True, null=True)
    permanent_adress_ward = models.BigIntegerField(blank=True, null=True)
    temporary_adress = models.CharField(max_length=100, blank=True, null=True)
    shift_time_start = models.TimeField(auto_now_add=True,  null=True, blank=True)
    shift_time_end = models.TimeField(auto_now_add=True,  null=True, blank=True)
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
