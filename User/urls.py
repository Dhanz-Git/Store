from django.urls import path
from .views import get_User,create_User,login_User
urlpatterns =[
path('users',get_User,name='get_user'),
path('create',create_User,name='create_user'),
path('login',login_User,name='login_User')


]
