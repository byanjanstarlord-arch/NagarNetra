from django.urls import path
from . import views

app_name = "ai_core"

urlpatterns = [
    path('dashboard/', views.ai_dashboard_view, name='dashboard'),
    path('health-check/trigger/', views.trigger_health_checks_api, name='trigger_health_checks'),
]
