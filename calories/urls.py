from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('add-food/', views.addCalorieFoods, name='add calories'),
    path('calories/', views.getCalories, name="Get calories")
]