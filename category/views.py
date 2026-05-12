from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import store,category,product
from .serializer import storeserializer,categoryserializer,productserializer
from rest_framework .decorators import api_view
from rest_framework .response import Response
from rest_framework import status
from django.shortcuts import render, get_object_or_404
@api_view(['GET'])
def get_store(request):
    stores = store.objects.all()
    serializer = storeserializer(stores,many = True)
    return Response(serializer.data,status=status.HTTP_200_OK)
@api_view(['POST'])
def create_store(request):
    serializer = storeserializer(data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'store created','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND)
@api_view(['GET'])
def get_category(request):
    categ = category.objects.all()
    serializer = categoryserializer(categ,many =True)
    return Response(serializer.data,status=status.HTTP_200_OK)
@api_view(['POST'])
def create_category(request):
    serializer = categoryserializer(data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'category updated','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND)
@api_view(['GET'])
def get_product(request):
    prod = product.objects.all()
    serializer = productserializer(prod,many =True,context ={'request':request})
    return Response(serializer.data,status=status.HTTP_200_OK)
@api_view(['POST'])
def create_product(request):
    serializer = productserializer(data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message':'product updated','data':serializer.data},status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_404_NOT_FOUND)
@api_view(['GET'])
def get_products(request,pk):
      prod=product.objects.get(pk=pk)
      serializer=productserializer(prod,context = {'request':request})
      return Response(serializer.data)
@api_view(['PUT'])
def update_product(request,pk):
     prod=product.objects.get(pk=pk)
     serializer=productserializer(prod,data=request.data)
     if serializer.is_valid():
      serializer.save()
      return Response({'message': 'user updated', 'product': serializer.data},status=status.HTTP_201_CREATED)
     return Response(serializer.error_messages,status=status.HTTP_400_BAD_REQUEST)
@api_view(['DELETE'])
def delete_product(request,pk):
     prod=product.objects.get(pk=pk)
     prod.delete()
     return Response(status=status.HTTP_204_NO_CONTENT)
def product_page(request, pk):
        prod = get_object_or_404(product, pk=pk)
        return render(request, 'product.html', {'product': prod})