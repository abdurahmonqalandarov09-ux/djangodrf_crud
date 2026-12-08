from django.urls import path
from .views import *

urlpatterns = [
    path('task/', task_list, name='task_list'),
    path('create_task/', create_task, name='create_task'),
    path('create_task_serializer/', create_task_serializer, name='create_task_serializer'),
    path('update_task/<int:task_id>/', update_task, name='update_task'),
    path('update_task_serializer/<int:task_id>/', update_task_serializer, name='update_task_serializer'),
    path('delete_task/<int:task_id>/', delete_task, name='delete_task')
]
