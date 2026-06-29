from django.urls import path
from . import views

app_name = "authority"

urlpatterns = [
    path('', views.authority_dashboard_view, name='dashboard_index'),
    path('dashboard/', views.authority_dashboard_view, name='dashboard'),
    path('issue/<uuid:issue_id>/', views.authority_issue_view, name='issue_details'),
    path('issue/<uuid:issue_id>/assign/', views.assign_officer_view, name='assign_officer'),
    path('issue/<uuid:issue_id>/status/', views.update_status_view, name='update_status'),
    path('issue/<uuid:issue_id>/resolve/', views.resolve_issue_view, name='resolve_issue'),
    path('analytics/', views.analytics_view, name='analytics'),
]
