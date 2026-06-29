# NagarNetra

# Software Design Specification

# SDS-012 – Analytics & Insights Dashboard

---

## Document Information

**Document ID:** NN-SDS-012

**Version:** 1.0

**Status:** Approved

**Module:** Analytics & Insights Dashboard

Dependencies

* SDS-001
* SDS-002
* SDS-003
* SDS-009
* SDS-010
* SDS-011

---

# 1. Django App

```text
analytics
```

---

# 2. Routes

```text
/analytics/

/analytics/issues/

/analytics/performance/

/analytics/ai/

/analytics/export/
```

Authentication Required

Authority / Admin Only

---

# 3. Templates

```text
templates/analytics/

dashboard.html

performance.html

ai_analytics.html
```

---

# 4. CSS

```text
analytics.css

charts.css

tables.css

responsive.css
```

---

# 5. JavaScript

```text
analytics.js

charts.js

filters.js

export.js

theme.js
```

---

# 6. Dashboard Layout

Navbar

↓

Sidebar

↓

Analytics Header

↓

KPI Cards

↓

Issue Analytics

↓

Department Analytics

↓

AI Analytics

↓

Map Analytics

↓

Performance Metrics

↓

Recent Trends

↓

Footer

---

# 7. KPI Cards

Total Issues

Open Issues

Resolved Issues

Critical Issues

Resolution Rate

Average Resolution Time

AI Accuracy

Citizen Satisfaction

---

# 8. Filters

Date Range

Department

Category

Priority

Severity

Status

Ward (Future)

Search

Reset

---

# 9. Issue Analytics

Bar Chart

Issues By Category

Line Chart

Issues Over Time

Pie Chart

Issue Status

Area Chart

Resolution Trend

---

# 10. Department Analytics

Department Name

Assigned

Resolved

Pending

Average Time

Efficiency Score

Leaderboard

---

# 11. AI Analytics

Total AI Requests

Provider Usage

Provider Success Rate

Average Response Time

Average Confidence

Provider Failures

Failover Count

Daily Requests

---

# 12. Citizen Analytics

New Users

Active Users

Reports Per Citizen

Most Active Locations

Top Categories

Citizen Satisfaction Score

---

# 13. Map Analytics

Heatmap

Issue Density

Category Distribution

Priority Distribution

Future Cluster Analysis

---

# 14. Performance Metrics

Average Resolution Time

Average Assignment Time

Pending Days

Critical Issue Delay

Officer Productivity

Department Productivity

---

# 15. Trend Analysis

Daily

Weekly

Monthly

Yearly

Comparison View

---

# 16. Export

CSV

Excel

PDF

Printable Report

---

# 17. Database Models

Issue

Department

AIRequest

AIProvider

Notification

User

Resolution

---

# 18. Services

```text
analytics/services/

analytics_service.py

chart_service.py

report_service.py

export_service.py

ai_analytics_service.py
```

---

# 19. Views

```text
analytics_dashboard_view

issue_analytics_view

performance_view

ai_analytics_view

export_view
```

---

# 20. URLs

```text
/analytics/

/analytics/issues/

/analytics/performance/

/analytics/ai/

/analytics/export/
```

---

# 21. Backend Flow

Load Filters

↓

Query Database

↓

Aggregate Data

↓

Generate Charts

↓

Calculate KPIs

↓

Render Dashboard

---

# 22. Charts

Chart.js

Bar

Line

Area

Pie

Doughnut

Radar

Progress

---

# 23. Loading States

KPI Skeleton

Chart Skeleton

Table Skeleton

Map Loader

---

# 24. Empty States

No Data

↓

Illustration

Message

Refresh Button

---

# 25. Error States

Analytics Failed

↓

Retry

Export Failed

↓

Retry

---

# 26. Components

KPI Cards

Chart Cards

Data Tables

Filter Panel

Export Button

Trend Cards

Leaderboard

Heatmap

---

# 27. Animations

Counter Animation

Chart Animation

Card Fade

Number Increment

Progress Animation

---

# 28. Theme Support

Light

Dark

Charts

Tables

Cards

Heatmap

Export Preview

---

# 29. Responsive

Desktop

Multi Column

Tablet

Reduced Grid

Mobile

Stacked Charts

Horizontal Scroll Tables

---

# 30. Security

Authority/Admin Only

Permission Validation

Secure Export

Audit Log

---

# 31. Performance

Database Aggregation

Cached Queries

Lazy Load Charts

Pagination

Indexed Queries

---

# 32. Deliverables

Analytics Dashboard

Chart System

KPI Cards

Export Module

Heatmap

Department Leaderboard

AI Analytics

Trend Analysis

---

# 33. Acceptance Criteria

✓ KPIs Display

✓ Charts Render

✓ Filters Work

✓ Export Works

✓ AI Analytics Display

✓ Department Metrics Display

✓ Responsive

✓ Theme Compatible

✓ Cached Queries Used

---

## Future Scope

Predictive Analytics

ML Trend Forecasting

Budget Planning

Resource Allocation Suggestions

Traffic Correlation

Weather Correlation

Smart City KPI Dashboard

---

**End of Document**

**Next**

**SDS-013 – Admin Dashboard & System Management**
