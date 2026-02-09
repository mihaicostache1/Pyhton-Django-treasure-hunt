from django.urls import path
from coderun_demo import views

urlpatterns = [
    path('compass/', views.compass_view, name='compass'),
    path('compass/add/', views.add_instruction, name='add_instruction'),  # Opțional pentru test
]