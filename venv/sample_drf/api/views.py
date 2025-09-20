from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from rest_framework.authtoken.models import Token
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from base.models import Item  # type: ignore
from .serializers import ItemSerializer

@api_view(['GET'])
def getData(request):
    items = Item.objects.all()
    serializer = ItemSerializer(items, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def addItem(request):
    serializer = ItemSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
    return Response(serializer.data)

def register(request):
    message = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if not username or not password:
            message = 'Username and password required'
        elif User.objects.filter(username=username).exists():
            message = 'Username already exists'
        else:
            User.objects.create_user(username=username, password=password)
            message = 'User registered! Please login.'
            return redirect('login')
    return render(request, 'api/register.html', {'message': message})

def login(request):
    message = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('home')
        else:
            message = 'Invalid credentials'
    return render(request, 'api/login.html', {'message': message})

@login_required(login_url='login')
def home(request):
    return render(request, 'api/home.html', {'username': request.user.username})

def logout(request):
    auth_logout(request)
    return redirect('landing')

def landing(request):
    return render(request, 'api/landing.html')