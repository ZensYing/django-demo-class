from django.urls import path
from . import views

app_name = 'occupation'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    path('analytics/', views.analytics, name='analytics'),
    
    # Occupation Types
    path('types/', views.occupation_type_list, name='occupation_type_list'),
    path('types/create/', views.occupation_type_create, name='occupation_type_create'),
    path('types/<int:pk>/edit/', views.occupation_type_edit, name='occupation_type_edit'),
    path('types/<int:pk>/delete/', views.occupation_type_delete, name='occupation_type_delete'),
    
    # Occupation Name Types
    path('name-types/', views.occupation_name_type_list, name='occupation_name_type_list'),
    path('name-types/create/', views.occupation_name_type_create, name='occupation_name_type_create'),
    path('name-types/<int:pk>/edit/', views.occupation_name_type_edit, name='occupation_name_type_edit'),
    path('name-types/<int:pk>/delete/', views.occupation_name_type_delete, name='occupation_name_type_delete'),
    
    # Profits
    path('profits/', views.profit_list, name='profit_list'),
    path('profits/create/', views.profit_create, name='profit_create'),
    path('profits/<int:pk>/edit/', views.profit_edit, name='profit_edit'),
    path('profits/<int:pk>/delete/', views.profit_delete, name='profit_delete'),
    
    # Occupations
    path('list/', views.occupation_list, name='occupation_list'),
    path('create/', views.occupation_create, name='occupation_create'),
    path('<int:pk>/', views.occupation_detail, name='occupation_detail'),
    path('<int:pk>/edit/', views.occupation_edit, name='occupation_edit'),
    path('<int:pk>/delete/', views.occupation_delete, name='occupation_delete'),
]
