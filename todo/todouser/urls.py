from django.urls import path
from todouser.views import *

urlpatterns=[
    path('dash',DashboardView.as_view(),name='dashb'),
    path('addtodo',AddTodoView.as_view(),name='addtodo'),
    path('deltodo/<int:id>',DeleteTodoView.as_view(),name='deltodo'),
    path('edittodo/<int:id>',EditTodoView.as_view(),name='edittodo')


    
]