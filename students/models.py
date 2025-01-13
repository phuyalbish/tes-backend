from django.db import models
from django.utils import timezone
from utils.save_image import save_to_student_media
from students.manager import AllStudentManager, HiddenStudentManager, ShownStudentManager, VerifiedStudentManager, NotVerifiedStudentManager
from trainings.models import Trainings


class Students(models.Model):
    name = models.CharField(max_length=100, blank=False, null=False)
    email = models.CharField(max_length=100, blank=False, null=False)
    phone = models.CharField(max_length=100, blank=False, null=False)
    qualifications = models.CharField(max_length=100, blank=True, null=True)
    education = models.CharField(max_length=100, blank=True, null=True)
    bio = models.CharField(max_length=100, blank=True, null=True)
    profile_img = models.ImageField(
        upload_to=save_to_student_media,
        null=True,
        blank=True,
        default='/default/default_image.png'
    )
    is_hidden = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    testimonial_heading = models.CharField(max_length=50, blank=True, null=True)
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