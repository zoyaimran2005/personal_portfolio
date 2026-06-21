from django.shortcuts import render

from bio.models import Bio
from education.models import Education
from skills.models import Skill
from experience.models import Experience
from projects.models import Project


def home(request):

    bio = Bio.objects.order_by('-id').first()

    education = Education.objects.all().order_by('-id')

    skills = Skill.objects.all().order_by('-id')

    experience = Experience.objects.all().order_by('-id')

    projects = Project.objects.all().order_by('-id')

    return render(request,'home/home.html',{
        'bio': bio,
        'education': education,
        'skills': skills,
        'experience': experience,
        'projects': projects
    })