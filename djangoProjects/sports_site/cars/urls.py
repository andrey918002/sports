from django.urls import path
from . import views

app_name = 'cars'  # namespace для шаблонов

urlpatterns = [
    path('', views.home, name='home'),         # /cars/
    path('toyota/', views.toyota, name='toyota'),
    path('honda/', views.honda, name='honda'),
    path('renault/', views.renault, name='renault'),
]

