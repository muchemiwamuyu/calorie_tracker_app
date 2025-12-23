from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import foodItemsForm
from .models import foodItems

# Create your views here.

def index(request):
    context = {'message': 'Welcome to the calorie tracking app'}

    return render( request, 'index.html', context)

def about(request):

    return render(request, 'about.html')

def addCalorieFoods(request):
    if request.method == 'POST':
        form = foodItemsForm(request.POST)
        
        if form.is_valid():
            form.save()
            messages.success(request, "Calories and food items has been successfully added")
            return redirect('Get calories')
        else:
            messages.error(request, "correct the error below")
        
    else:
        form = foodItemsForm()

    return render(request, "add_items.html", {"form": form})

def getCalories(request):
    if request.method == 'GET':
        calories = foodItems.objects.all()

        return render(request, "calories_list.html", {"calories": calories})