from django.db import models

class AllStudentManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().all()


class HiddenStudentManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_hidden=True)
    

class ShownStudentManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_hidden=False)

class VerifiedStudentManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_verified=True)

class NotVerifiedStudentManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_verified=True)
