from django.urls import path # type: ignore
from .views import *

app_name = 'adminapp'

urlpatterns = [
    path('',Home,name='home'),
    path('edit/<int:user_id>/', edit_user, name='edit_user'),
    path('delete/<int:user_id>/', delete_user, name='delete_user'),
    path('add-doctor/', add_doctor, name='add_doctor'),

]