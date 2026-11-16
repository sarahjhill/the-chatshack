import os

from django.conf import settings
from django.core.files.base import ContentFile
from django.db import migrations

# The posters/photos already exist as static files in the React app's
# public/images/ folder (checked in to git). This migration copies them
# into the new uploaded-image fields so Scott's admin already shows the
# real pictures instead of blanks - he can replace any of them with his
# own upload later, same as any other image field.
FRONTEND_PUBLIC = os.path.normpath(
    os.path.join(settings.BASE_DIR, "..", "public", "images")
)


def _read(*parts):
    path = os.path.join(FRONTEND_PUBLIC, *parts)
    try:
        with open(path, "rb") as f:
            return f.read()
    except OSError:
        return None


ANNOUNCEMENTS = [
    {
        "place": "Scarborough",
        "status": "100% confirmed",
        "poster_file": ("events", "scarborough-announcement.webp"),
        "body": (
            "The ChatShack is incorporating with Help In Crisis Scarborough, bringing our free, "
            "peer-led support to Scarborough and the surrounding areas."
        ),
        "order": 1,
    },
    {
        "place": "Sheffield",
        "status": "100% confirmed",
        "poster_file": ("events", "sheffield-announcement.webp"),
        "body": (
            "The ChatShack is incorporating with Homeless And Missing People, a valuable resource "
            "bringing our support to Sheffield and South Yorkshire."
        ),
        "order": 2,
    },
]

TIMELINE = [
    {
        "tag": "Every Monday evening",
        "title": "Homeless Mental Health Support Team",
        "icon": "Home",
        "body": (
            "Our outreach team is out in Cardiff city centre every Monday evening, giving advice and "
            "support to the most vulnerable. If you'd like to help us out, or feel your own homeless "
            "service could use us, get in touch."
        ),
        "link_label": "More about our outreach",
        "link_url": "/homeless-outreach",
        "images": [("events", "homeless-monday-poster.webp")],
        "order": 1,
    },
    {
        "tag": "Every Tuesday, 6.30pm – 8.30pm",
        "title": "In-person groups — alternating Men's & Women's",
        "icon": "Users",
        "location": "Community Space, upstairs in Tesco Extra Gabalfa",
        "body": (
            "We always try to make the distribution of resources fair to everyone, so our Tuesday "
            "groups alternate week to week — a Men's Group one week, a Women's Group the next. "
            "This is YOUR group, so every session can look a little different: coloring and quiet "
            "chat one week, a structured discussion the next."
        ),
        "images": [
            ("events", "mens-walk-talk-poster.webp"),
            ("events", "womens-support-poster.webp"),
            ("events", "mens-meet-greet-poster.webp"),
            ("events", "ladies-colouring-poster.webp"),
        ],
        "order": 2,
    },
    {
        "tag": "Other Tuesdays in the month",
        "title": "Community Walk & Talk",
        "icon": "Footprints",
        "body": (
            "On any other Tuesday available that month, we bring the whole community together for a "
            "Walk & Talk Event. These are priceless — they build more connections than the groups "
            "alone, and we invite some of our partners along to explain how they can help you."
        ),
        "images": [("events", "community-walk-talk-poster.webp")],
        "order": 3,
    },
]


def seed(apps, schema_editor):
    Announcement = apps.get_model("content", "Announcement")
    TimelineStop = apps.get_model("content", "TimelineStop")
    TimelineImage = apps.get_model("content", "TimelineImage")

    for a in ANNOUNCEMENTS:
        obj, created = Announcement.objects.get_or_create(
            place=a["place"],
            defaults={
                "status": a["status"],
                "body": a["body"],
                "order": a["order"],
                "is_active": True,
            },
        )
        if created:
            data = _read(*a["poster_file"])
            if data:
                try:
                    obj.poster.save(a["poster_file"][-1], ContentFile(data), save=True)
                except Exception:
                    # No image-storage credentials configured in this
                    # environment (e.g. local dev with no Cloudinary env
                    # vars) - the text content still seeds fine, and the
                    # poster can be uploaded through admin whenever needed.
                    pass

    for t in TIMELINE:
        stop, created = TimelineStop.objects.get_or_create(
            title=t["title"],
            defaults={
                "tag": t["tag"],
                "icon": t["icon"],
                "location": t.get("location", ""),
                "body": t["body"],
                "link_label": t.get("link_label", ""),
                "link_url": t.get("link_url", ""),
                "order": t["order"],
                "is_active": True,
            },
        )
        if created:
            for i, parts in enumerate(t.get("images", [])):
                data = _read(*parts)
                if data:
                    img = TimelineImage(stop=stop, order=i)
                    try:
                        img.image.save(parts[-1], ContentFile(data), save=True)
                    except Exception:
                        pass


def unseed(apps, schema_editor):
    Announcement = apps.get_model("content", "Announcement")
    TimelineStop = apps.get_model("content", "TimelineStop")
    Announcement.objects.filter(place__in=[a["place"] for a in ANNOUNCEMENTS]).delete()
    TimelineStop.objects.filter(title__in=[t["title"] for t in TIMELINE]).delete()


class Migration(migrations.Migration):
    dependencies = [("content", "0010_announcement_timelinestop_timelineimage")]
    operations = [migrations.RunPython(seed, unseed)]
