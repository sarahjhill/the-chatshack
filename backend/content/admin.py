from django import forms
from django.contrib import admin
from django.shortcuts import redirect
from unfold.admin import ModelAdmin, StackedInline
from unfold.contrib.forms.widgets import WysiwygWidget

from .models import (
    Announcement,
    ContentBlock,
    HomePageContent,
    ListItem,
    PageHero,
    Partner,
    SiteSettings,
    TimelineImage,
    TimelineStop,
)


class HomePageContentForm(forms.ModelForm):
    content = forms.JSONField(
        widget=forms.Textarea(attrs={"rows": 30, "style": "font-family: monospace; width: 100%;"})
    )

    class Meta:
        model = HomePageContent
        fields = ["content"]


@admin.register(HomePageContent)
class HomePageContentAdmin(ModelAdmin):
    form = HomePageContentForm
    readonly_fields = ["updated_at"]

    def has_add_permission(self, request):
        # Singleton - there's only ever one row, so hide "Add" once it exists.
        return not HomePageContent.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        # Skip the list page entirely and go straight to editing the one row.
        obj = HomePageContent.load()
        return redirect("admin:content_homepagecontent_change", obj.pk)


@admin.register(SiteSettings)
class SiteSettingsAdmin(ModelAdmin):
    fieldsets = (
        (
            "Contact details",
            {
                "fields": (
                    "contact_email",
                    "contact_phone",
                    "whatsapp_number",
                    "facebook_url",
                    "messenger_handle",
                )
            },
        ),
        (
            "Branding (shown in the navbar and footer on every page)",
            {
                "fields": (
                    "site_name",
                    "tagline_1",
                    "tagline_2",
                    "logo",
                    "footer_quote",
                    "footer_copyright_text",
                )
            },
        ),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = SiteSettings.load()
        return redirect("admin:content_sitesettings_change", obj.pk)


class ContentBlockForm(forms.ModelForm):
    """Uses a WYSIWYG (rich text) editor for the body, so Scott can bold
    text, add links and bullet points, etc. without writing any HTML."""

    class Meta:
        model = ContentBlock
        fields = "__all__"
        widgets = {"body": WysiwygWidget}


class ListItemForm(forms.ModelForm):
    class Meta:
        model = ListItem
        fields = "__all__"
        widgets = {"description": WysiwygWidget}


class ContentBlockInline(StackedInline):
    model = ContentBlock
    form = ContentBlockForm
    extra = 0
    fields = ["section", "order", "heading", "body", "image", "link_text", "link_url"]
    verbose_name = "Text section"
    verbose_name_plural = "Text sections on this page"


class ListItemInline(StackedInline):
    model = ListItem
    form = ListItemForm
    extra = 0
    fields = ["section", "order", "title", "description", "image"]
    verbose_name = "Card / list item"
    verbose_name_plural = "Cards & list items on this page"


@admin.register(PageHero)
class PageHeroAdmin(ModelAdmin):
    """Everything editable on one page, in one place: the banner at the
    top (this model's own fields), then every text section and every
    card/list item on that page (as inlines below), each with its own
    add/remove controls."""

    list_display = ["page", "title", "subtitle"]
    fields = ["page", "eyebrow", "title", "subtitle", "image"]
    inlines = [ContentBlockInline, ListItemInline]

    def has_add_permission(self, request):
        # One row per page only - the 7 pages are fixed, created by the
        # initial data migration, so Scott only ever edits the existing ones.
        return False

    def has_delete_permission(self, request, obj=None):
        return False

class PartnerForm(forms.ModelForm):
    """Uses a WYSIWYG (rich text) editor for the intro, so Scott can bold
    text or add a link without writing any HTML."""

    class Meta:
        model = Partner
        fields = "__all__"
        widgets = {"intro": WysiwygWidget}


@admin.register(Partner)
class PartnerAdmin(ModelAdmin):
    """Partners shown in the sliding row on the homepage and the
    Partners & Resources page. Order controls the sequence; untick
    "Is active" to hide one without deleting it."""

    form = PartnerForm
    list_display = ["order", "name", "is_active"]
    list_display_links = ["name"]
    list_editable = ["order", "is_active"]
    fields = ["name", "logo", "logo_url", "url", "link_label", "intro", "order", "is_active"]


class AnnouncementForm(forms.ModelForm):
    """Uses a WYSIWYG (rich text) editor for the announcement text."""

    class Meta:
        model = Announcement
        fields = "__all__"
        widgets = {"body": WysiwygWidget}


@admin.register(Announcement)
class AnnouncementAdmin(ModelAdmin):
    """Announcements shown in the sidebar on the Events & Groups page
    (e.g. Scarborough, Sheffield). Order controls the sequence; untick
    "Is active" to hide one without deleting it."""

    form = AnnouncementForm
    list_display = ["order", "place", "status", "is_active"]
    list_display_links = ["place"]
    list_editable = ["order", "is_active"]
    fields = ["place", "status", "poster", "body", "order", "is_active"]


class TimelineStopForm(forms.ModelForm):
    """Uses a WYSIWYG (rich text) editor for the description."""

    class Meta:
        model = TimelineStop
        fields = "__all__"
        widgets = {"body": WysiwygWidget}


class TimelineImageInline(StackedInline):
    model = TimelineImage
    extra = 0
    fields = ["image", "alt", "order"]
    verbose_name = "Photo"
    verbose_name_plural = "Photos for this entry"


@admin.register(TimelineStop)
class TimelineStopAdmin(ModelAdmin):
    """The "A Week With The ChatShack" timeline on the Events & Groups
    page. Order controls the sequence; untick "Is active" to hide one
    without deleting it. Add photos for this entry at the bottom of the
    page."""

    form = TimelineStopForm
    list_display = ["order", "title", "tag", "is_active"]
    list_display_links = ["title"]
    list_editable = ["order", "is_active"]
    fields = [
        "tag",
        "title",
        "icon",
        "location",
        "body",
        "link_label",
        "link_url",
        "video",
        "video_poster",
        "video_label",
        "order",
        "is_active",
    ]
    inlines = [TimelineImageInline]

