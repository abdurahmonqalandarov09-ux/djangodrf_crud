from django.urls import path
from .views import *


urlpatterns = [
    path('registration/', registration, name='regisration'),
    path('login/', login_user, name='login'),
    path('logout/', logout_user, name='logout')
]
