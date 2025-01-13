from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import include, path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView
)

urlpatterns = [
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('admin/', admin.site.urls),  
    path('api/', include('users.urls')),
    path('api/', include('products.urls')),
    path('api/', include('offers.urls')),
    path('api/', include('trainings.urls')),
    path('api/', include('students.urls')),
    path('api/', include('certifications.urls')),
    path('api/send-mail/', include('mail.urls')),
    path('api/', include('faqs.urls')),
    path('api/', include('features.urls')),
    path('api/', include('survey.urls')),
    path('api/', include('inquiry.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
