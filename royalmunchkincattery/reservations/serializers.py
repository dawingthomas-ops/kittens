from rest_framework import serializers

from kittens.models import Kitten
from .models import Reservation


class ReservationCreateSerializer(serializers.ModelSerializer):
    kitten_slug = serializers.SlugRelatedField(
        source="kitten", slug_field="slug", queryset=Kitten.objects.exclude(status=Kitten.Status.ADOPTED)
    )

    class Meta:
        model = Reservation
        fields = [
            "id", "kitten_slug", "full_name", "email", "phone", "shipping_city",
            "shipping_state", "message",
        ]
        read_only_fields = ["id"]
