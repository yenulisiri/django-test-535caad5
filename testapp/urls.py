from django.urls import path
from . import views

urlpatterns = [
    path('calculations/', views.CalculationAPIView.as_view(), name='calculation-list'),
    path('calculations/<int:pk>/', views.CalculationDetailAPIView.as_view(), name='calculation-detail'),
    path('users/create/', views.UserCreateAPIView.as_view(), name='user-create'),
    path('profile/', views.UserProfileAPIView.as_view(), name='user-profile'),
]