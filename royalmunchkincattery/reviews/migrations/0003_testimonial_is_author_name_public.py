import uuid

from django.db import migrations, models


REVIEW_NAMESPACE = uuid.UUID("57b8d72a-2d31-4db4-b97f-bc4c4758e721")
REVIEWER_NAMES = [
    "Emily Carter",
    "Michael Thompson",
    "Sarah Williams",
    "Daniel Robinson",
    "Olivia Martinez",
    "James Anderson",
    "Sophia Davis",
    "Christopher Lewis",
    "Amanda Wilson",
    "Benjamin Clark",
]


def publish_reviewer_names(apps, schema_editor):
    testimonial_model = apps.get_model("reviews", "Testimonial")
    for index, name in enumerate(REVIEWER_NAMES, start=1):
        testimonial_model.objects.filter(
            pk=uuid.uuid5(REVIEW_NAMESPACE, str(index))
        ).update(author_name=name, is_author_name_public=True)


def hide_reviewer_names(apps, schema_editor):
    testimonial_model = apps.get_model("reviews", "Testimonial")
    for index in range(1, len(REVIEWER_NAMES) + 1):
        testimonial_model.objects.filter(
            pk=uuid.uuid5(REVIEW_NAMESPACE, str(index))
        ).update(author_name="Customer", is_author_name_public=False)


class Migration(migrations.Migration):

    dependencies = [
        ('reviews', '0002_publish_verified_customer_reviews'),
    ]

    operations = [
        migrations.AddField(
            model_name='testimonial',
            name='is_author_name_public',
            field=models.BooleanField(default=False, help_text='The customer explicitly agreed to public attribution.'),
        ),
        migrations.RunPython(publish_reviewer_names, hide_reviewer_names),
    ]
