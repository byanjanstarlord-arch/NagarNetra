"""
Location Service
Stores location objects in database.
"""
from apps.issues.models import Location

class LocationService:
    @staticmethod
    def save_location(lat, lng, address, landmark="", city="", state="", country="", postal_code=""):
        return Location.objects.create(
            latitude=lat,
            longitude=lng,
            formatted_address=address,
            landmark=landmark,
            city=city,
            state=state,
            country=country,
            postal_code=postal_code
        )
