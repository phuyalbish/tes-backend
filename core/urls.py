from django.conf import settings
from django.conf.urls import handler404  # pylint: disable=unused-import
from django.conf.urls.static import static
from django.contrib import admin
from django.shortcuts import render
from django.urls import include, path, re_path
from django.views.static import serve as static_serve
from rest_framework_simplejwt.views import (TokenObtainPairView,
                                            TokenRefreshView, TokenVerifyView)

handler404 = "core.views.custom_404"  # pylint: disable=invalid-name


def custom_404(request, _):
    return render(request, "404.html", status=404)


urlpatterns = [
    path("api/token/verify/", TokenVerifyView.as_view(), name="token_verify"),
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("admin/", admin.site.urls),
    path("api/", include("users.urls")),
    path("api/", include("products.urls")),
    path("api/", include("offers.urls")),
    path("api/", include("trainings.urls")),
    path("api/", include("students.urls")),
    path("api/", include("certifications.urls")),
    path("api/send-mail/", include("mail.urls")),
    path("api/", include("faqs.urls")),
    path("api/", include("features.urls")),
    path("api/", include("survey.urls")),
    path("api/", include("inquiry.urls")),
    path("api/", include("visits.urls")),
]


if settings.DEBUG:

    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


if not settings.DEBUG:
    urlpatterns += [
        re_path(
            r"^media/(?P<path>.*)$",
            static_serve,
            {
                "document_root": settings.MEDIA_ROOT,
            },
        ),
    ]
