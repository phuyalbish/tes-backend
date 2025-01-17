import os
import secrets
from django.core.files.storage import FileSystemStorage
from django.utils.deconstruct import deconstructible
from django.conf import settings

def generate_unique_filename(filename):
    base, extension = os.path.splitext(filename)
    random_string = secrets.token_hex(8)  
    unique_filename = f"{random_string}{extension}"
    return unique_filename

def save_to_user_media(instance, filename):
    unique_filename = generate_unique_filename(filename)
    return os.path.join("user_images", unique_filename)


def save_to_category_media(instance, filename):
    unique_filename = generate_unique_filename(filename)
    return os.path.join("category_images", unique_filename)

def save_to_basic_media(instance, filename):
    unique_filename = generate_unique_filename(filename)
    return os.path.join("basic_images", unique_filename)



def save_to_product_media(instance, filename):
    unique_filename = generate_unique_filename(filename)
    return os.path.join("product_images", unique_filename)



def save_to_offer_media(instance, filename):
    unique_filename = generate_unique_filename(filename)
    return os.path.join("offer_images", unique_filename)


def save_to_training_media(instance, filename):
    unique_filename = generate_unique_filename(filename)
    return os.path.join("training_images", unique_filename)



def save_to_student_media(instance, filename):
    unique_filename = generate_unique_filename(filename)
    return os.path.join("student_images", unique_filename)

def save_to_certification_media(instance, filename):
    unique_filename = generate_unique_filename(filename)
    return os.path.join("certification_images", unique_filename)



def save_to_brand_media(instance, filename):
    unique_filename = generate_unique_filename(filename)
    return os.path.join("brand_images", unique_filename)


def save_to_product_slide_media(instance, filename):
    unique_filename = generate_unique_filename(filename)
    return os.path.join("product_slide_images", unique_filename)