from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views import View

from core.middleware import client_ip
from kittens.models import Kitten
from .emails import notify_reservation_submission
from .forms import ReservationForm
from .models import Reservation


class ReservationFormView(View):
    """Server-rendered reservation form, progressively enhanced by JS for the
    animated stepper. Works fully without JavaScript."""

    template_name = "reservations/form.html"

    def _kitten(self, slug):
        return get_object_or_404(Kitten.objects.exclude(status=Kitten.Status.ADOPTED), slug=slug)

    def _context(self, kitten, form):
        return {
            "kitten": kitten,
            "form": form,
            "breadcrumbs": [("Home", "/"), ("Kittens", "/kittens/"), (kitten.name, kitten.get_absolute_url()), ("Reserve", "")],
        }

    def get(self, request, kitten_slug):
        kitten = self._kitten(kitten_slug)
        return render(request, self.template_name, self._context(kitten, ReservationForm()))

    def post(self, request, kitten_slug):
        kitten = self._kitten(kitten_slug)
        form = ReservationForm(request.POST)
        if form.is_valid():
            if form.is_spam:  # honeypot tripped: pretend success, save nothing
                return redirect(reverse("reservations:thank_you", kwargs={"kitten_slug": kitten.slug}))
            reservation = form.save(commit=False)
            reservation.submission_key = form.cleaned_data["submission_key"]
            reservation.kitten = kitten
            reservation.ip_address = client_ip(request)
            try:
                with transaction.atomic():
                    reservation.save()
            except IntegrityError:
                existing = Reservation.objects.filter(submission_key=reservation.submission_key).select_related("kitten").first()
                if existing is None:
                    raise
                return redirect(
                    reverse(
                        "reservations:thank_you_details",
                        kwargs={"kitten_slug": existing.kitten.slug, "reservation_id": existing.pk},
                    )
                )
            notify_reservation_submission(reservation)
            return redirect(
                reverse(
                    "reservations:thank_you_details",
                    kwargs={"kitten_slug": kitten.slug, "reservation_id": reservation.pk},
                )
            )
        return render(request, self.template_name, self._context(kitten, form), status=422)


class ReservationThankYouView(View):
    def get(self, request, kitten_slug, reservation_id=None):
        kitten = get_object_or_404(Kitten, slug=kitten_slug)
        context = {"kitten": kitten}
        if reservation_id:
            reservation = get_object_or_404(
                Reservation.objects.select_related("kitten"),
                pk=reservation_id,
                kitten=kitten,
            )
            context["reservation"] = reservation
        return render(request, "reservations/thank_you.html", context)
