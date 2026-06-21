from django.shortcuts import render
from .models import Education

def education_site(request):

    education = Education.objects.all().order_by('-id')

    return render(
        request,
        'education/education.html',
        {'education': education}
    )