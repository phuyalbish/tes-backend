from django.contrib import admin

from students.models import Students
from students.forms import StudentForm



@admin.register(Students)
class StidentAdmin(admin.ModelAdmin):
    form = StudentForm
    list_filter = ['is_verified', 'is_hidden']
