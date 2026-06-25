from apps.base.models import Settings, FooterSettings


def site_settings(request):
    return {
        'site_settings': Settings.objects.first(),
        'footer': FooterSettings.objects.first()
    }

