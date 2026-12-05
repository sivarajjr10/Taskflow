from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta


class Subscription(models.Model):

    PLAN_CHOICES = [
        ('Free', 'Free'),
        ('Premium', 'Premium'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    plan = models.CharField(
        max_length=20,
        choices=PLAN_CHOICES,
        default='Free'
    )

    start_date = models.DateTimeField(
        default=timezone.now
    )

    end_date = models.DateTimeField(
        null=True,
        blank=True
    )

    is_active = models.BooleanField(default=True)

    def activate_premium(self):
        self.plan = 'Premium'
        self.start_date = timezone.now()
        self.end_date = self.start_date + timedelta(days=30)
        self.is_active = True
        self.save()

    def is_premium_active(self):
        return (
            self.plan == 'Premium'
            and self.is_active
            and self.end_date is not None
            and self.end_date > timezone.now()
        )

    def __str__(self):
        return f"{self.user.username} - {self.plan}"