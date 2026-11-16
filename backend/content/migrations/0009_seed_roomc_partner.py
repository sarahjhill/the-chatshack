from django.db import migrations

# New partner added after the Partner table was first seeded (0008) - uses
# get_or_create by name so this is safe to run even if someone has already
# added "RoomC" themselves in admin, and reversible by simply deleting it.
ROOMC = {
    "name": "RoomC",
    "logo_url": "/images/partners/roomc.webp",
    "url": "https://roomc.app",
    "link_label": "roomc.app",
    "intro": "An all-in-one housing management and listing platform helping operators manage "
    "properties, residents, payments and available beds - connecting families, "
    "caseworkers and agencies with housing providers worldwide. Founded by Danielle Robinson.",
    "order": 6,
}


def seed_roomc(apps, schema_editor):
    Partner = apps.get_model("content", "Partner")
    Partner.objects.get_or_create(name=ROOMC["name"], defaults={**ROOMC, "is_active": True})


def remove_roomc(apps, schema_editor):
    Partner = apps.get_model("content", "Partner")
    Partner.objects.filter(name=ROOMC["name"]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("content", "0008_seed_partners"),
    ]

    operations = [
        migrations.RunPython(seed_roomc, remove_roomc),
    ]
