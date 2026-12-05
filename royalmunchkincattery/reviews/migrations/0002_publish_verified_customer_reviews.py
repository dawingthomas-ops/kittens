import uuid

from django.db import migrations
from django.utils import timezone


REVIEW_NAMESPACE = uuid.UUID("57b8d72a-2d31-4db4-b97f-bc4c4758e721")
REVIEWS = [
    "Absolutely in love with my little Munchkin! She is playful, affectionate, and has already become the centre of attention in our home. Bringing a new kitten into the family has been such a joyful experience.",
    "Our little boy is everything we hoped for. He is curious, playful, and loves being around people. He has settled into our home and quickly become a much-loved member of the family.",
    "I couldn't resist those adorable little legs and beautiful eyes! My kitten is sweet, full of personality, and always finding new ways to make us smile.",
    "Our kitten is energetic, curious, and incredibly affectionate. Watching him explore his new surroundings has been so much fun. We are happy to have a new furry companion.",
    "Our little kitten has brought so much happiness into the family. She is gentle, playful, and loves attention. We are enjoying every moment with her.",
    "Our Munchkin is such a character! He loves exploring, playing with toys, and following us around. He brings plenty of fun and laughter into our home.",
    "I've always admired Munchkin cats, and having one as part of the family is wonderful. She is affectionate, beautiful, and has the sweetest personality.",
    "Our little companion has settled in nicely. He enjoys playtime, loves attention, and has quickly become part of our daily routine. We are delighted to have him.",
    "Such a lovely kitten with a personality to match! She is playful during the day and enjoys curling up beside me when things quiet down. I absolutely adore her.",
    "Adding a kitten to our family has brought so many happy moments. He is playful, curious, and already has a special place in our hearts.",
]


def publish_reviews(apps, schema_editor):
    testimonial_model = apps.get_model("reviews", "Testimonial")
    user_model = testimonial_model._meta.get_field("approved_by").remote_field.model
    approver_id = (
        user_model.objects.filter(is_active=True, is_superuser=True)
        .order_by("pk")
        .values_list("pk", flat=True)
        .first()
    )
    approved_at = timezone.now()

    for index, body in enumerate(REVIEWS, start=1):
        testimonial_model.objects.update_or_create(
            pk=uuid.uuid5(REVIEW_NAMESPACE, str(index)),
            defaults={
                "author_name": "Customer",
                "author_city_state": "",
                "rating": 5,
                "body": body,
                "is_approved": True,
                "approved_at": approved_at,
                "approved_by_id": approver_id,
            },
        )


def remove_reviews(apps, schema_editor):
    testimonial_model = apps.get_model("reviews", "Testimonial")
    ids = [uuid.uuid5(REVIEW_NAMESPACE, str(index)) for index in range(1, len(REVIEWS) + 1)]
    testimonial_model.objects.filter(pk__in=ids).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("reviews", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(publish_reviews, remove_reviews),
    ]
