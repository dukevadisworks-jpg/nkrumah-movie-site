from .models import SiteSettings, BannerImage


def site_settings(request):
    return {
        "site_settings": SiteSettings.objects.first(),
        "banner_images": BannerImage.objects.filter(active=True),
    }