from django.contrib import admin
from django.urls import path, include
from .views import index, delete_task, toggle_task, edit_task, signup, CustomLoginView

urlpatterns = [
    path('', index, name="home"),
    path('delete/<int:id>/', delete_task, name="delete"),
    path('toggle/<int:id>/', toggle_task, name="toggle"),
    path('edit/<int:id>/',edit_task,name="edit"),
         path('accounts/login/', CustomLoginView.as_view(), name='login'),
    path('accounts/', include('django.contrib.auth.urls')),

    path('signup/',signup, name='signup')
]
