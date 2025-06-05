from cloudinary.models import CloudinaryField
from cloudinary.uploader import destroy, upload
from django.db import models
from utils.save_image import convert_image_to_webp, generate_unique_filename

from django import forms

class HomeImageProcessingMixin(models.Model):
    image = models.ImageField(upload_to="default/", null=True, blank=True)

    class Meta:
        abstract = True

    def delete(self, *args, **kwargs):
        if self.image:
            self.image.delete(save=False)
        super().delete(*args, **kwargs)

    def save(self, *args, **kwargs):
        if self.image:
            try:
                old_instance = self.__class__.objects.get(pk=self.pk)
                image_changed = old_instance.image != self.image
                if image_changed and old_instance.image:
                    old_instance.image.delete(save=False)
            except self.__class__.DoesNotExist:
                image_changed = True

            if image_changed:
                if not self.image.name.lower().endswith(".webp"):
                    unique_filename = generate_unique_filename(".webp")
                    converted_file = convert_image_to_webp(self.image)
                    self.image.save(unique_filename, converted_file, save=False)
                else:
                    self.image.name = generate_unique_filename(".webp")

        super().save(*args, **kwargs)

from django.core.exceptions import ObjectDoesNotExist
from cloudinary.uploader import upload, destroy
from cloudinary.models import CloudinaryField
from django.db import models

class CloudinaryImageProcessingMixin(models.Model):
    image = CloudinaryField("image", null=True, blank=True)

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        old_image = None

        if self.pk:
            try:
                old_instance = self.__class__.objects.get(pk=self.pk)
                old_image = old_instance.image
            except ObjectDoesNotExist:
                pass

        if hasattr(self.image, "file"):
            model_name = self.__class__.__name__.lower()
            uploaded = upload(
                self.image,
                format="webp",
                folder=f"{model_name}/",
                transformation=[{"quality": "auto"}],
            )
            self.image = uploaded["public_id"]

            if old_image and old_image.public_id != self.image:
                destroy(old_image.public_id)

        super().save(*args, **kwargs)


class ImageSizeValidationMixin:
    MAX_IMAGE_SIZE = 9 * 1024 * 1024  # 9MB

    def clean_image(self):
        image = self.cleaned_data.get("image")
        if image and hasattr(image, "size") and image.size > self.MAX_IMAGE_SIZE:
            raise forms.ValidationError("Image file size exceeds the maximum allowed size of 9 MB.")
        return image
