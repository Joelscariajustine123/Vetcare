from django.urls import path
from . import views

app_name = 'pet_owner'

urlpatterns = [
    path('', views.owner_dashboard, name="home"),
    path('book-appointment/', views.book_appointment, name="book_appointment"),
    path('add-pet/', views.add_pet, name="add_pet"),
]
