from django.urls import path
from .views import *

urlpatterns = [
    path('', PhoneListView.as_view(), name='phone_list'),
    path('create/', PhoneCreateView.as_view(), name='phone_create'),
    path('update/<int:pk>/', PhoneUpdateView.as_view(), name='phone_update'),
    path('delete/<int:pk>/', PhoneDeleteView.as_view(), name='phone_delete'),
]