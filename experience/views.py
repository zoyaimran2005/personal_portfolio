from django.shortcuts import render
from .models import Experience

def experience_site(request):

    experience = Experience.objects.all().order_by('-id')

    return render(
        request,
        'experience/experience.html',
        {'experience': experience}
    )