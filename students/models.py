from django.db import models
from django.utils import timezone
from utils.save_image import save_to_student_media
from students.manager import AllStudentManager, HiddenStudentManager, ShownStudentManager


class Students(models.Model):
    name = models.CharField(max_length=100, blank=False, null=False)
    qualifications = models.CharField(max_length=100, blank=False, null=False) 
    education = models.CharField(max_length=100, blank=False, null=False) 
    bio = models.CharField(max_length=100, blank=False, null=False) 
    profile_img = models.ImageField(upload_to=save_to_student_media, null=True, blank=True, default='/default/default_image.png')
    is_hidden = models.BooleanField(default=False)
    testimonial_heading = models.CharField(max_length=50, blank=True, null=True)
    testimonial_body = models.CharField(max_length=200, blank=True, null=True)
    created_by = models.IntegerField(null=True)
    created_at = models.DateTimeField(default=timezone.now)
    modified_by = models.IntegerField(null=True)

    objects = AllStudentManager()
    hidden = HiddenStudentManager()
    shown = ShownStudentManager()

    class Meta:
        db_table = "students"

    def __str__(self):
        return f"{self.id}: {self.name}"