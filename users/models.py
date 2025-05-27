from django.contrib.auth.models import (AbstractBaseUser, Group, Permission,
                                        PermissionsMixin)
from django.db import models
from django.utils import timezone

from utils.save_image import save_to_user_media

from .manager import (AdminDeletedManager, AdminManager, StaffDeletedManager,
                      StaffManager, SuperUserManager, UserManager)


class Users(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=50, null=False, unique=True)
    fullname = models.CharField(max_length=50)
    position = models.CharField(max_length=100)
    img_profile = models.ImageField(
        upload_to=save_to_user_media,
        null=True,
        blank=True,
        default="/default/default_image.png",
    )
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_deleted = models.BooleanField(default=False)
    is_hidden = models.BooleanField(default=False)
    created_by = models.IntegerField(null=True)
    created_at = models.DateTimeField(default=timezone.now)
    modified_by = models.IntegerField(null=True)

    groups = models.ManyToManyField(Group, related_name="staff_permission", blank=True)
    user_permissions = models.ManyToManyField(
        Permission, related_name="staff_permission", blank=True
    )
    objects = UserManager()
    admin = AdminManager()
    superuser = SuperUserManager()
    staff = StaffManager()
    staffdeleted = StaffDeletedManager()
    admindeleted = AdminDeletedManager()

    USERNAME_FIELD = "username"

    def __str__(self):
        return self.username

    class Meta:
        db_table = "users"
