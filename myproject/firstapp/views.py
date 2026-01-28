from django.shortcuts import render
from rest_framework import viewsets
from .models import Student
from .serializers import StudentSerializer

def index(request):
    context = {
        'message': 'This is the home page'
    }
    return render(request, 'firstapp/index.html', context=context)

def contacts(request):
    context = {
        'email': 'contact@example.com'
    }
    return render(request, 'firstapp/contacts.html', context=context)

def about(request):
    context = {
        'email': 'about@example.com'
    }
    return render(request, 'firstapp/about.html', context=context)
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


