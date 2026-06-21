from django.shortcuts import render
from .models import Project

def projects_site(request):

    projects = Project.objects.all().order_by('-id')

    return render(
        request,
        'projects/projects.html',
        {'projects': projects}
    )