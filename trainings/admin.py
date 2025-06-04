from django.contrib import admin
from trainings.forms import TrainingForm, TrainingImageForm
from trainings.models import (TrainingFAQ, TrainingImages, Trainings,
                              TrainingSyllabus)

admin.site.register(TrainingSyllabus)
admin.site.register(TrainingFAQ)



@admin.register(Trainings)
class TrainingAdmin(admin.ModelAdmin):
    form = TrainingForm


@admin.register(TrainingImages)
class TrainingImageAdmin(admin.ModelAdmin):
    form = TrainingImageForm