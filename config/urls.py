from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.urls import include, path

urlpatterns = [
    path("", include("sizemate.urls")),
]
urlpatterns += staticfiles_urlpatterns()