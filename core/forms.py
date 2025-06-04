from django import forms

class ImageSizeValidationMixin:
    MAX_IMAGE_SIZE = 9 * 1024 * 1024  # 9 MB

    def clean_image(self):
        image = self.cleaned_data.get("image")
        if image and image.size > self.MAX_IMAGE_SIZE:
            raise forms.ValidationError("Image file size exceeds the maximum allowed size of 9 MB.")
        return image
