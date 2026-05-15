from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('students/add/', views.add_student, name='add_student'),
    path('results/add/', views.add_result, name='add_result'),
    path('results/', views.result_list, name='result_list'),
]