from django.urls import path
from . import views

app_name = "citizen"

urlpatterns = [
    path('', views.index, name='index'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('reports/', views.my_reports_view, name='reports'),
    path('nearby/', views.nearby_issues_view, name='nearby'),
    path('notifications/', views.notification_view, name='notifications'),
    path('profile/', views.profile_view, name='profile'),
    path('settings/', views.settings_view, name='settings'),
]



