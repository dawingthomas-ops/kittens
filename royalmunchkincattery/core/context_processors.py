from types import SimpleNamespace

from django.conf import settings
from django.db import DatabaseError

from .landing_pages import LANDING_PAGES
from .models import SiteSettings


def site_meta(request):
    """Inject site-wide SEO and only public-facing site settings."""
    try:
        site_settings = SiteSettings.load()
    except DatabaseError:  # e.g. before the first migration
        site_settings = SiteSettings()

    public_settings = SimpleNamespace(
        tagline=site_settings.tagline,
        contact_email=site_settings.contact_email,
        instagram_url=site_settings.instagram_url,
        facebook_url=site_settings.facebook_url,
        tiktok_url=site_settings.tiktok_url,
        youtube_url=site_settings.youtube_url,
        same_as=site_settings.same_as,
    )

    return {
        "SITE_NAME": settings.SITE_NAME,
        "SITE_SHORT_NAME": settings.SITE_SHORT_NAME,
        "SITE_DOMAIN": settings.SITE_DOMAIN,
        "SITE_URL": f"https://{settings.SITE_DOMAIN}",
        "GOOGLE_SITE_VERIFICATION": settings.GOOGLE_SITE_VERIFICATION,
        "BING_SITE_VERIFICATION": settings.BING_SITE_VERIFICATION,
        "GA_MEASUREMENT_ID": settings.GA_MEASUREMENT_ID,
        "SITE_DEFAULT_DESCRIPTION": settings.SITE_DEFAULT_DESCRIPTION,
        "SITE_DEFAULT_KEYWORDS": settings.SITE_DEFAULT_KEYWORDS,
        "TWITTER_HANDLE": settings.TWITTER_HANDLE,
        "site_settings": public_settings,
        "FOOTER_LANDING_LINKS": [(slug, p["nav_label"]) for slug, p in LANDING_PAGES.items()],
    }
