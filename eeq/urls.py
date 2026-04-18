from django.contrib import admin
from django.urls import path,include
from . import views
from django.views.generic import TemplateView


urlpatterns = [
    path('',views.home),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    path('login/', views.login, name="user-login"),
    path('register/', views.register, name="user-register")
]

