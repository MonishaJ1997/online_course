

# Register your models here.
from django.contrib import admin
from .models import Course

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'level')   # columns in list page
    list_filter = ('level',)            # right sidebar filter
    search_fields = ('title',)          # top search box (by title)
