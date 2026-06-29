from django.urls import path
from . import views

app_name = "issues"

urlpatterns = [
    path('report/', views.report_issue_view, name='report_issue'),
    path('report/submit/', views.submit_issue_view, name='submit_issue'),
    path('report/success/<uuid:issue_id>/', views.report_success_view, name='report_success'),
    path('report/details/<uuid:issue_id>/', views.issue_details_view, name='issue_details'),
    path('report/timeline/<uuid:issue_id>/', views.issue_timeline_view, name='issue_timeline'),
    path('report/comment/<uuid:issue_id>/', views.add_comment_view, name='add_comment'),
    path('api/analyze/', views.analyze_api, name='analyze_api'),
]

