from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django import forms
from .models import Users

class UserCreationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Users
        fields = ('username', 'fullname', 'is_staff', 'is_superuser')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])
        if commit:
            user.save()
        return user

class CustomUserAdmin(BaseUserAdmin):
    add_form = UserCreationForm
    model = Users
    list_display = ("username", "fullname", "is_superuser", "is_staff", "is_active")
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('fullname',)}),
        ('Permissions', {'fields': ( 'is_superuser', 'is_staff', 'is_active', 'groups', 'user_permissions')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'fullname', 'password', 'is_superuser', 'is_staff', 'is_active'),
        }),
    )
    search_fields = ('username', 'fullname')
    ordering = ('username',)

admin.site.register(Users, CustomUserAdmin)