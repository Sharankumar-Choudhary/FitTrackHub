from django.shortcuts import render
from .models import User, FitnessClass, Reservation
from django.utils import timezone


def dashboard(request):

    total_members = User.objects.filter(
        role='MEMBER'
    ).count()

    today_classes = FitnessClass.objects.filter(
        schedule_time__date=timezone.now().date()
    ).count()

    active_reservations = Reservation.objects.filter(
        status='ACTIVE'
    ).count()

    context = {
        'total_members': total_members,
        'today_classes': today_classes,
        'active_reservations': active_reservations
    }

    return render(
        request,
        'dashboard.html',
        context
    )