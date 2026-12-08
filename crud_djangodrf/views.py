from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from .models import *
from .serializer import *
from django.contrib.auth.decorators import login_required





@api_view(['GET'])
@login_required
def task_list(request):
    tasks = Task.objects.all()
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)




@api_view(['POST'])
@login_required
def create_task(request):
    title = request.data.get('title')
    caption = request.data.get('caption')
    user_id = request.data.get('user_id')
    if not title or not caption or not user_id:
        return Response({'error ': 'Title, caption and user are required'}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.filter(id=user_id).first()
    if not user:
        return Response({'error': 'User is not found.'}, status=status.HTTP_404_NOT_FOUND)
    task = Task.objects.create(title=title, caption=caption, user=user)
    return Response({'message': 'Task created successfully', 'task_id': task.id}, status=status.HTTP_201_CREATED)




@api_view(['POST'])
@login_required
def create_task_serializer(request):
    serializer = TaskSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Task created successfully', 'task+id': serializer.data}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




@api_view(['PUT'])
@login_required
def update_task(request, id):
    task = Task.objects.filter(id=id).first()
    if not task:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
    title = request.data.get('title')
    caption = request.data.get('caption')
    user_id = request.data.get('user')
    complited = request.data.get('complited')
    if not title or not caption or not user_id or not complited:
        return Response({'error': 'Title, caption, user_id and complited are required'}, status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.filter(id=user_id).first()
    if not user:
        return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
    task.title = title
    task.caption = caption
    task.user = user
    task.complited = complited
    task.save()
    return Response({'message': 'Task updated successfully'}, status=status.HTTP_200_OK)




@api_view(['PUT', 'PATCH'])
@login_required
def update_task_serializer(request, id):
    task = Task.objects.filter(id=id).first()
    if not task:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
    serializer = TaskSerializer(task, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Task updated successfully', 'task': serializer.data}, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




@api_view(['DELETE'])
@login_required
def delete_task(request, id):
    task = Task.objects.filter(id=id).first()
    if not task:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)
    task.delete()
    return Response({'message': 'Task deleted succeffully'}, status=status.HTTP_200_OK)






