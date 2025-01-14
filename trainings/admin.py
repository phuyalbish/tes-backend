from django.contrib import admin
from trainings.models import Trainings, TrainingImages, TrainingSyllabus, TrainingFAQ
admin.site.register(Trainings)
admin.site.register(TrainingSyllabus)
admin.site.register(TrainingFAQ)
admin.site.register(TrainingImages)
