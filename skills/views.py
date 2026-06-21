from django.shortcuts import render
from .models import Skill

def skills_site(request):

    skills = Skill.objects.all().order_by('-id')

    return render(
        request,
        'skills/skills.html',
        {'skills': skills}
    )