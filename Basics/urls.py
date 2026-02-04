from Basics import views
from django.urls import path

urlpatterns = [
    path('Sum', views.Sum, name='sum'),
    path('Calculator', views.Calculator, name='calculator'),
    path('Largest',views.Largest, name='largest')
]