# tracking/apps.py
from django.apps import AppConfig
from tracking.db_wrapper import track_queries

class TrackingConfig(AppConfig):
    name = "tracking"

    def ready(self):
        track_queries()
