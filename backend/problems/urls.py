from django.urls import path
from . import views

app_name = 'problems'

urlpatterns = [
    path('detail/<int:problem_id>', views.detail, name='problem_detail'),
    path('execute/<int:problem_id>', views.execute, name='execute')
]