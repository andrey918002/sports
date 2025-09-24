from django.urls import path
from . import views

app_name = 'weekdays'  # namespace для шаблонов

urlpatterns = [
    path('', views.index, name='home'),
]
