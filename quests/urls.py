from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('quests/', views.quest_list, name='quest_list'),
    path('quests/<int:pk>/', views.quest_detail, name='quest_detail'),
    path('locations/', views.location_list, name='location_list'),
    path('locations/<int:pk>/', views.location_detail, name='location_detail'),
    path('chatbot/', views.chatbot, name='chatbot')
]