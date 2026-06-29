from django.urls import path
from . import views

app_name = "admin_panel"

urlpatterns = [
    path('', views.admin_dashboard_view, name='dashboard_index'),
    path('dashboard/', views.admin_dashboard_view, name='dashboard'),
    path('users/', views.users_view, name='users'),
    path('departments/', views.departments_view, name='departments'),
    path('logs/', views.logs_view, name='logs'),
    path('system/', views.system_health_view, name='system'),
    path('settings/', views.settings_view, name='settings'),
]
