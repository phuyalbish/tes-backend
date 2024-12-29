from django.db import models
from django.utils import timezone
from django.utils.text import slugify
from utils.save_image import save_to_training_media
from trainings.manager import AllTrainingManager, HiddenTrainingManager, ShownTrainingManager


class Trainings(models.Model):
    LEVEL_CHOICES = (
        ('basic', 'Basic'),
        ('intermediate', 'Intermediate'),
        ('advance', 'Advance'),
    )
    CERTIFICATE_CHOICES = (
        ('provided', 'Providec'),
        ('not_provided', 'Not Provided'),
        ('exam_based', 'Exam Based'),
    )
    
    name = models.CharField(max_length=100, blank=False, null=False)
    description = models.CharField(max_length=1000, blank=False, null=False) 
    duration = models.CharField(max_length=20, blank=False, null=False) 
    price = models.IntegerField(default=0, null=False) 
    slug = models.SlugField(unique=True, null=False, blank=True)
    start_date = models.DateTimeField(default=timezone.now)
    end_date = models.DateTimeField(default=timezone.now)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='basic')
    certificated = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='provided')
    eligibility = models.CharField(max_length=200, blank=False, null=False)
    seats = models.IntegerField(default=0, null=False) 
    main_img = models.ImageField(upload_to=save_to_training_media, null=True, blank=True, default='/default/default_image.png')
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
   
class TrainingImages(models.Model):
    training = models.ForeignKey(Trainings, on_delete=models.CASCADE, related_name="training_images")
    caption = models.CharField(max_length=200, blank=False, null=False)
    other_images = models.ImageField(upload_to=save_to_training_media, null=True, blank=True, default='/default/default_image.png')
    
    class Meta:
        db_table = "training_images"

    def __str__(self):
        return f"{self.id}: {self.training}"