from django.shortcuts import render
from .models import Bio

def bio_site(request):

    bio = Bio.objects.order_by('-id').first()

    return render(
        request,
        'bio/bio.html',
        {'bio': bio}
    )