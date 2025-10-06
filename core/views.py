from django.shortcuts import render
from django.conf import settings
from .models import Notice, Classroom, Student, Teacher, Fee

def home(request):
    notices = Notice.objects.order_by('-created_at')[:5]
    stats = {
        'students': Student.objects.count(),
        'teachers': Teacher.objects.count(),
        'classes': Classroom.objects.count(),
        'pending_fees': Fee.objects.filter(paid=False).count(),
    }
    context = {
        'notices': notices,
        'stats': stats,
        'school_name': settings.SCHOOL_NAME,
        'school_address': settings.SCHOOL_ADDRESS,
        'school_email': settings.SCHOOL_EMAIL,
    }
    return render(request, 'core/home.html', context)

def about(request):
    return render(request, 'core/about.html')

def contact(request):
    return render(request, 'core/contact.html')
