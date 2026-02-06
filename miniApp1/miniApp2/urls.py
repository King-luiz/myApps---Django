from django.urls import path
from . import views
from django.contrib import admin



urlpatterns = [
    path('', views.index, name='index'),
    path('counter', views.counter, name='counter'),
]

urlpatterns = [
    path('',views.index2, name='index2'),
    path('register', views.register, name='register'),
    path('login', views.login, name='login'),
    path('logout', views.logout, name='logout'),
    path('post/<str:pk>', views.post, name='post'),
    path('counter2', views.counter2, name='counter2'),

    
]

