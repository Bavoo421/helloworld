from django.urls import path
from . import views

app_name = 'geba'

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('projects/', views.projects, name='projects'),
    path('csr/', views.csr, name='csr'),
    path('environment-safety/', views.environment_safety, name='environment_safety'),
    path('team/', views.team, name='team'),
    path('contact/', views.contact, name='contact'),
]
