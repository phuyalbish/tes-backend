from django.db import models
from django.utils import timezone
from django.utils.text import slugify

from core.models import BaseModel
from trainings.manager import (AllTrainingManager, HiddenTrainingManager,
                               ShownTrainingManager)
from utils.save_image import save_to_training_media


class Trainings(BaseModel):
    LEVEL_CHOICES = (
        ("Basic", "Basic"),
        ("Intermediate", "Intermediate"),
        ("Advanced", "Advanced"),
        ("Core", "Core"),
    )
    CERTIFICATE_CHOICES = (
        ("Provided", "Provided"),
        ("Not Provided", "Not Provided"),
        ("Exam Based", "Exam Based"),
    )
    name = models.CharField(max_length=100, blank=False, null=False)
    description = models.CharField(max_length=1000, blank=False, null=False)
    duration = models.CharField(max_length=20, blank=False, null=False)
    price = models.IntegerField(default=0, null=False)
    slug = models.SlugField(unique=True, null=False, blank=True)
    start_date = models.DateTimeField(default=timezone.now)
    end_date = models.DateTimeField(default=timezone.now)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="Basic")
    key_topics=models.CharField(max_length=150, blank=False, null=False, default="Default Topic")
    certificated = models.CharField(
        max_length=20, choices=CERTIFICATE_CHOICES, default="Provided"
    )
    eligibility = models.CharField(
        max_length=100, blank=False, null=False, default="No Prior Knowledge Required"
    )
    seats = models.IntegerField(default=0, null=False)
    main_img = models.ImageField(
        upload_to=save_to_training_media,
        null=True,
        blank=True,
        default="/default/default_image.png",
    )
    is_hidden = models.BooleanField(default=False)
    created_by = models.IntegerField(null=True)
    created_at = models.DateTimeField(default=timezone.now)
    modified_by = models.IntegerField(null=True)

    objects = AllTrainingManager()
    hidden = HiddenTrainingManager()
    shown = ShownTrainingManager()

    class Meta:
        db_table = "trainings"

    def __str__(self):
        return f"{self.id}: {self.name}"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    @classmethod
    def get_levels(self):
        return dict(self.LEVEL_CHOICES)


class TrainingImages(BaseModel):
    training = models.ForeignKey(
        Trainings, on_delete=models.CASCADE, related_name="training_images"
    )
    caption = models.CharField(max_length=200, blank=False, null=False)
    other_images = models.ImageField(
        upload_to=save_to_training_media,
        null=True,
        blank=True,
        default="/default/default_image.png",
    )

    class Meta:
        db_table = "training_images"

    def __str__(self):
        return f"{self.id}: {self.training}"


class TrainingSyllabus(BaseModel):
    training = models.ForeignKey(
        "Trainings", on_delete=models.CASCADE, related_name="training_syllabus"
    )
    blank = False
    null = False
    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="subheadings",
    )
    hours = models.IntegerField(default=0, blank=False, null=False)
    title = models.CharField(max_length=100, blank=False, null=False)
    description = models.TextField(blank=True, null=True)

    class Meta:
        db_table = "training_syllabus"

    def __str__(self):
        return f"{self.title} (ID: {self.id})"


class TrainingFAQ(BaseModel):
    training = models.ForeignKey(
        "Trainings",
        on_delete=models.CASCADE,
        blank=False,
        null=False,
        related_name="training_faqs",
    )

    blank = False
    null = False
    question = models.TextField(blank=False, null=False)
    description = models.TextField(blank=False, null=False)

    def __str__(self):
        return f"{self.id}: {self.question}"

    class Meta:
        db_table = "training_faqs"
