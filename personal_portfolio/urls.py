from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from index.views import index
from bio.views import bio_site
from education.views import education_site
from skills.views import skills_site
from experience.views import experience_site
from projects.views import projects_site

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('', index, name='index'),
# ]
from django_distill import distill_path
from index.views import index

urlpatterns = [
     path('admin/', admin.site.urls),
    distill_path('', index, name='index'),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )