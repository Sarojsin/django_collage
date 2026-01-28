from django.urls import path, include
from rest_framework.routers import DefaultRouter
from firstapp import views

router = DefaultRouter()
router.register(r'students', views.StudentViewSet)

urlpatterns = [
    path('', views.index, name='index'),
    path('contacts/', views.contacts, name='contacts'),
    path('about/', views.about, name='about'), # Add this line
    path('api/', include(router.urls)),
]

