from django.db import models
from django.contrib.auth.models import BaseUserManager


class UserManager(BaseUserManager):

    use_in_migration = True

    def create_user(self, email, password=None,  **extra_fields):
        if not email:
            raise ValueError('Email is Required')
        if not password:
            raise ValueError('Password is Required')
        user = self.model(email=self.normalize_email(email), **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra_fields):
        extra_fields.setdefault('is_admin', True)
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        if extra_fields.get('is_admin') is not True and extra_fields.get('is_staff') is not True:
            raise ValueError('Admin must have is_admin = True')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Admin must have is_superuser = True')

        return self.create_user(email, password,  **extra_fields)
    

    def create_admin(self, email, password, **kwargs):
            if not email:
                raise ValueError("Email is required")
            if not password:
                raise ValueError('Password is Required')
            
            kwargs.setdefault("is_admin", True)
            kwargs.setdefault("is_staff", True)
            user = self.model(email=email, **kwargs)
            user.set_password(password)
            user.save()
            return user

    def getAdmin(self):
            try:
                res = super().get_queryset().filter(is_admin=True).filter(is_deleted=False, is_disabled=False)
            except:
                return "No Data Found"
            return res


class AdminManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_admin=True, is_superuser=False)

class SuperUserManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_superuser=True)
     
class StaffManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_superuser=False, is_admin=False)

class AdminDeletedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_admin=True, is_deleted=True, is_superuser=False)
    

class StaffDeletedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter( is_deleted=True, is_superuser=False, is_admin=False)