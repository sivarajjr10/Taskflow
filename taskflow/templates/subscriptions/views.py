from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Subscription





@login_required
def subscription_page(request):
    subscription, created = Subscription.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        if not subscription.is_premium_active():
            subscription.activate_premium()
            messages.success(
                request,
                'Premium activated successfully!'
            )
        else:
            messages.info(
                request,
                'You already have an active Premium subscription.'
            )

        return redirect('subscription')

    return render(
        request,
        'subscriptions/subscription.html',
        {'subscription': subscription}
    )
