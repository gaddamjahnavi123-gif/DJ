from django.urls import path
from . import views
urlpatterns=[
    path('all-teachers/',views.teacher_list,name='all-teachers')
]