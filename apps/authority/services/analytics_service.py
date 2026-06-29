from django.db.models import Count, Avg
from apps.issues.models import Issue, Department
from typing import Dict, Any, List

class AnalyticsService:
    @staticmethod
    def get_analytics_payload(department=None) -> Dict[str, Any]:
        """
        Returns structured dataset formatting for authority charts dashboard.
        """
        issues_qs = Issue.objects.all()
        if department:
            issues_qs = issues_qs.filter(department=department)

        # 1. Category Breakdown
        categories = list(
            issues_qs.values('category')
            .annotate(count=Count('id'))
            .order_by('-count')
        )
        cat_labels = [c['category'] for c in categories]
        cat_counts = [c['count'] for c in categories]

        # 2. Status Breakdown
        statuses = list(
            issues_qs.values('status')
            .annotate(count=Count('id'))
            .order_by('-count')
        )
        status_labels = [s['status'] for s in statuses]
        status_counts = [s['count'] for s in statuses]

        # 3. Monthly Trends (mock dates or real aggregated dates)
        trends = list(
            issues_qs.extra(select={'month': "strftime('%Y-%m', reported_at)"})
            .values('month')
            .annotate(count=Count('id'))
            .order_by('month')
        )
        trend_labels = [t['month'] for t in trends]
        trend_counts = [t['count'] for t in trends]

        return {
            "categories": {
                "labels": cat_labels,
                "data": cat_counts
            },
            "statuses": {
                "labels": status_labels,
                "data": status_counts
            },
            "trends": {
                "labels": trend_labels,
                "data": trend_counts
            }
        }
