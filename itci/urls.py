from django.contrib import admin
from django.urls import path, re_path
from authentication import views as auth_view;
from employee import views as employee_view;
from room import views as room_view;

urlpatterns = [
    path('', auth_view.admin_login),
    path('login/', auth_view.admin_login, name='login'),
    path('logout/', auth_view.admin_logout, name='logout'),

    path('employee/', employee_view.employee_list, name='employee_list'),
    path('employee/add/', employee_view.employee_add, name='employee_add'),
    re_path(r'^employee/update/(?P<status>\w+):(?P<id>[0-9a-zA-Z-_]+)/$', employee_view.employee_update, name='employee_edit'),
    
    path('room/', room_view.room_list, name='room_list'),
    path('room/add/', room_view.room_add, name='room_add'),
    re_path(r'^room/update/(?P<status>\w+):(?P<id>[0-9a-zA-Z-_]+)/$', room_view.room_update, name='room_edit'),
    re_path(r"room/occupant/form/(?P<room_id>[0-9a-zA-Z-_]+)/$", room_view.occupant_form, name="occupant_form"),
    re_path(r"room/occupant/delete/(?P<id>[0-9a-zA-Z-_]+)/$", room_view.occupant_delete, name="occupant_delete"
),

]
