from django.urls import path
from .views import get_contact,create_contact
urlpatterns =[
path('contact',get_contact,name='get_contact'),
path('create',create_contact,name='create_contact')
]