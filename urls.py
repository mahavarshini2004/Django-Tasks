
from django.urls import path
from . import views

urlpatterns = [

    path('', views.register_employee, name='register_employee'),

    path('employees/', views.employee_list, name='employee_list'),

]
