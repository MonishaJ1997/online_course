
from django.shortcuts import render
from .models import Course

def course_list(request):
    courses = Course.objects.all()

    search = request.GET.get('search')
    level = request.GET.get('level')

    if search:
        courses = courses.filter(title__icontains=search)
    if level:
        courses = courses.filter(level=level)

    return render(request, 'courses/course_list.html', {'courses': courses})

