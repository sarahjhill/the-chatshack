from rest_framework import serializers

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


class HomePageContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomePageContent
        fields = ["content", "updated_at"]


class SiteSettingsSerializer(serializers.ModelSerializer):
    logo = serializers.ImageField(use_url=True, required=False)

    class Meta:
        model = SiteSettings
        fields = [
            "contact_email",
            "contact_phone",
            "whatsapp_number",
            "facebook_url",
            "messenger_handle",
            "site_name",
            "tagline_1",
            "tagline_2",
            "logo",
            "footer_quote",
            "footer_copyright_text",
        ]


class PageHeroSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True, required=False)

    class Meta:
        model = PageHero
        fields = ["eyebrow", "title", "subtitle", "image"]


class ContentBlockSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True, required=False)

    class Meta:
        model = ContentBlock
        fields = ["section", "order", "heading", "body", "image", "link_text", "link_url"]


class ListItemSerializer(serializers.ModelSerializer):
    image = serializers.ImageField(use_url=True, required=False)

    class Meta:
        model = ListItem
        fields = ["section", "order", "title", "description", "image"]

class PartnerSerializer(serializers.ModelSerializer):
    logo = serializers.SerializerMethodField()

    class Meta:
        model = Partner
        fields = ["name", "logo", "url", "link_label", "intro"]

    def get_logo(self, obj):
        if obj.logo:
            request = self.context.get("request")
            url = obj.logo.url
            return request.build_absolute_uri(url) if request else url
        return obj.logo_url or None


class AnnouncementSerializer(serializers.ModelSerializer):
    poster = serializers.SerializerMethodField()

    class Meta:
        model = Announcement
        fields = ["place", "status", "poster", "body"]

    def get_poster(self, obj):
        if not obj.poster:
            return None
        request = self.context.get("request")
        url = obj.poster.url
        return {
            "src": request.build_absolute_uri(url) if request else url,
            "alt": f"{obj.place} announcement poster",
        }


class TimelineImageSerializer(serializers.ModelSerializer):
    src = serializers.SerializerMethodField()

    class Meta:
        model = TimelineImage
        fields = ["src", "alt"]

    def get_src(self, obj):
        request = self.context.get("request")
        url = obj.image.url
        return request.build_absolute_uri(url) if request else url


class TimelineStopSerializer(serializers.ModelSerializer):
    images = TimelineImageSerializer(many=True, read_only=True)
    link = serializers.SerializerMethodField()
    video = serializers.SerializerMethodField()

    class Meta:
        model = TimelineStop
        fields = ["tag", "title", "icon", "location", "body", "images", "link", "video"]

    def get_link(self, obj):
        if not obj.link_url:
            return None
        return {"to": obj.link_url, "label": obj.link_label or "Learn more"}

    def get_video(self, obj):
        if not obj.video:
            return None
        request = self.context.get("request")
        src = obj.video.url
        poster = obj.video_poster.url if obj.video_poster else ""
        return {
            "src": request.build_absolute_uri(src) if request else src,
            "poster": request.build_absolute_uri(poster) if (request and poster) else poster,
            "label": obj.video_label,
        }
