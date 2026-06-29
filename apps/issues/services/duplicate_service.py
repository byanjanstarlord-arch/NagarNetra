"""
Duplicate Service
Performs geographical distance duplicate checking.
"""
from apps.issues.models import Issue
from math import radians, cos, sin, asin, sqrt

class DuplicateService:
    @staticmethod
    def calculate_distance(lat1, lon1, lat2, lon2):
        """
        Haversine formula to compute distance in meters between coordinates.
        """
        # Convert decimal degrees to radians 
        lon1, lat1, lon2, lat2 = map(radians, [float(lon1), float(lat1), float(lon2), float(lat2)])

        # Haversine formula 
        dlon = lon2 - lon1 
        dlat = lat2 - lat1 
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * asin(sqrt(a)) 
        r = 6371000 # Radius of earth in meters.
        return c * r

    @classmethod
    def check_for_duplicates(cls, category, latitude, longitude, radius_meters=50.0):
        """
        Looks for open issues of same category within 50 meters.
        """
        active_issues = Issue.objects.filter(
            category=category,
            status__in=['Submitted', 'AI Analysed', 'Assigned', 'In Progress']
        )
        
        for issue in active_issues:
            dist = cls.calculate_distance(
                latitude, longitude,
                issue.location.latitude, issue.location.longitude
            )
            if dist <= radius_meters:
                return issue # Found duplicate issue
                
        return None
