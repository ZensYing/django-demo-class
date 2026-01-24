from django.urls import path
from . import views

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Feedback Types
    path('types/', views.feedback_type_list, name='feedback_type_list'),
    path('types/create/', views.feedback_type_create, name='feedback_type_create'),
    path('types/<int:pk>/edit/', views.feedback_type_edit, name='feedback_type_edit'),
    path('types/<int:pk>/delete/', views.feedback_type_delete, name='feedback_type_delete'),
    
    # Feedbacks
    path('feedbacks/', views.feedback_list, name='feedback_list'),
    path('feedbacks/create/', views.feedback_create, name='feedback_create'),
    path('feedbacks/<int:pk>/', views.feedback_detail, name='feedback_detail'),
    path('feedbacks/<int:pk>/edit/', views.feedback_edit, name='feedback_edit'),
    path('feedbacks/<int:pk>/delete/', views.feedback_delete, name='feedback_delete'),
    
    # Attachments
    path('feedbacks/<int:feedback_pk>/attachments/add/', views.attachment_add, name='attachment_add'),
    path('attachments/<int:pk>/delete/', views.attachment_delete, name='attachment_delete'),
    path('attachments/<int:pk>/download/', views.attachment_download, name='attachment_download'),
]
