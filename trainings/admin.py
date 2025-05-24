from django.contrib import admin

from trainings.models import (TrainingFAQ, TrainingImages, Trainings,
                              TrainingSyllabus)

admin.site.register(Trainings)
admin.site.register(TrainingSyllabus)
admin.site.register(TrainingFAQ)
admin.site.register(TrainingImages)
