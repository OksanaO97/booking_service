from celery import shared_task
import time
from django.conf import settings
from django.core.mail import send_mail
from booking_manager.models import Booking
from django.utils import timezone
from datetime import timedelta
from django.core.cache import cache




@shared_task
def add(x, y):
    time.sleep(30)
    return x + y


@shared_task
def mul(x, y):
    return x * y


@shared_task
def send_confirm(booking_id):
    try:
        booking = Booking.objects.select_related('booking_service','client__user', 'barber__user').get(id = booking_id)
    except Booking.DoesNotExist:
        return f'Booking with id={booking_id} not found'



    if not booking.client.user.email:
        return f'Client for booking id={booking_id} has no email'


    subject = 'Barbershop Appointment Confirmation'
    message = (
        f'You have booked an appointment at our barbershop.\n'
        f'Date and time: {booking.visit_time}.\n'
        f'Service: {booking.booking_service}.\n'
        f'Barber: {booking.barber.user.first_name}.\n'
        f'We look forward to seeing you!'
    )


    send_mail(
        subject=subject,
        message=message,
        from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'our.barbershop@mail.com'),
        recipient_list=[booking.client.user.email],
        fail_silently=False,
    )
    return f'Confirmation email sent to {booking.client.user.email}'



@shared_task
def check_bookings():
    deleted_bookings, _ = Booking.objects.filter(visit_time__lt=timezone.now(), is_active=False).delete()
    return f'Deleted {deleted_bookings} unconfirmed expired bookings'


@shared_task
def booking_report():
    today_bookings = Booking.objects.filter(created_at__date=timezone.localdate())
    total_count = today_bookings.count()
    today_active_bookings = today_bookings.filter(is_active=True).count()
    today_inactive_bookings = today_bookings.filter(is_active=False).count()
    return (
        f'Bookings summary for {timezone.localdate()}: '
        f'total — {total_count}, '
        f'confirmed — {today_active_bookings}, '
        f'unconfirmed — {today_inactive_bookings}.'
    )



@shared_task
def send_reminders():
    now = timezone.now()
    next_24 = now + timedelta(hours=24)
    bookings = Booking.objects.select_related('booking_service', 'client__user', 'barber__user').filter(visit_time__gte=now,
                                                                                                        visit_time__lte=next_24,
                                                                                                        is_active=True)

    sent_count = 0
    for booking in bookings:
        cache_key = f'booking_reminder_sent_{booking.id}'
        if cache.get(cache_key) is not None:
            continue

        if not booking.client.user.email:
            continue

        subject = 'Barbershop Appointment Reminder'
        message = (
            f'This is a reminder of your upcoming appointment at our barbershop.\n'
            f'Date and time: {booking.visit_time}.\n'
            f'Service: {booking.booking_service}.\n'
            f'Barber: {booking.barber.user.first_name}.\n'
            f'We look forward to seeing you!'
        )
        send_mail(
            subject=subject,
            message=message,
            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'our.barbershop@mail.com'),
            recipient_list=[booking.client.user.email],
            fail_silently=False,
        )
        cache.set(cache_key, True, timeout=25 * 3600)
        sent_count += 1

    return f'Reminders sent: {sent_count}'
