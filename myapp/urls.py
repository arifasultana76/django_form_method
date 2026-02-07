from django.urls import path
from .views import *

urlpatterns=[
    path('',home,name='home'),
    path('department/',department_list,name='department_list'),
    path('add_dept/',add_dept,name='add_dept'),
    path('edit_dept/<int:id>/',edit_dept,name='edit_dept'),
    path('delete_dept/<int:id>/',delete_dept,name='delete_dept'),


    path('info/',info_list,name='info_list'),
    path('add_info/',add_info,name='add_info'),
    path('edit_info/<int:id>/',edit_info,name='edit_info'),
    path('delete_info/<int:id>/',delete_info,name='delete_info'),


]











