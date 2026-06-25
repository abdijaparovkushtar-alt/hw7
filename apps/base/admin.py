from django.contrib import admin
from apps.base.models import (
    Settings, SLide, Stat, FeatureSection, Feature,
    HeroSection, AboutSection, AboutValue, TeamMember,
    HowToOrderSection, HowToOrderStep, ContactInfo, ContactMessage,
    FooterSettings, Destination
)

admin.site.register(Settings)
admin.site.register(SLide)
admin.site.register(FeatureSection)
admin.site.register(HeroSection)
admin.site.register(AboutSection)
admin.site.register(HowToOrderSection)
admin.site.register(ContactInfo)
admin.site.register(FooterSettings)


@admin.register(Stat)
class StatAdmin(admin.ModelAdmin):
    list_display = ('number', 'label', 'order')
    list_editable = ('order',)


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('icon', 'title', 'order')
    list_editable = ('order',)


@admin.register(AboutValue)
class AboutValueAdmin(admin.ModelAdmin):
    list_display = ('icon', 'title', 'order')
    list_editable = ('order',)


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'order')
    list_editable = ('order',)


@admin.register(HowToOrderStep)
class HowToOrderStepAdmin(admin.ModelAdmin):
    list_display = ('icon', 'title', 'order')
    list_editable = ('order',)


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'order')
    list_editable = ('order',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at')
    readonly_fields = ('name', 'email', 'phone', 'message', 'created_at')
    search_fields = ('name', 'email', 'phone', 'message')
    list_filter = ('created_at',)

