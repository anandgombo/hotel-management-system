from . import entities
from .branding import APP_TAGLINE, APP_TITLE

DEMO_USERNAME = "demo"
DEMO_PASSWORD = "Demo@2026"


def app_context(request):
    return {
        "app_title": APP_TITLE,
        "app_tagline": APP_TAGLINE,
        "nav_entities": entities.ENTITIES,
        "demo_username": DEMO_USERNAME,
        "demo_password": DEMO_PASSWORD,
    }
