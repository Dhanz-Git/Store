from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import User
from .serializers import Userserializer
from rest_framework .decorators import api_view
from rest_framework .response import Response
from rest_framework import status
@api_view(['GET'])
def get_User(request):
    Food  = User.objects.all()
    serializer = Userserializer(Food,many = True)
    return Response(serializer.data,status=status.HTTP_200_OK)
@api_view(['POST'])
def create_User(request):
    email = request.data.get('email')
    b=request.data.get('password')
    c=request.data.get('confirmpassword')
    serializer = Userserializer(data = request.data)
    if User.objects.filter(email=email).exists():
        return Response({'message':'email already exits'},status=status.HTTP_400_BAD_REQUEST)
    if b!=c:
        return Response({'message':"password doesn't match"},status=status.HTTP_400_BAD_REQUEST)
  
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'registered ','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND)


@api_view(['POST'])
def login_User(request):
    email =request.data.get('email')
    p= request.data.get('password')
    if User.objects.filter(email=email).exists():
        data=User.objects.filter(email=email).first()
        if data.password!=p:
            return Response({'message':'Password Invalid'},status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response({'message':'login successfull'},status=status.HTTP_201_CREATED)
    else:
        return Response({'message':'user not exits'},status=status.HTTP_400_BAD_REQUEST)
    
