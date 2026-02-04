from django.contrib import admin
from .models import Student

# Register your models here.
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'roll', 'program', 'age')
    search_fields = ('name', 'program')
    list_filter = ('program',)

admin.site.register(Student, StudentAdmin)

