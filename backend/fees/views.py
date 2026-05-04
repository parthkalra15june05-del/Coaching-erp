from django.shortcuts import render
from .models import Fee
from django.db.models import Sum, Count

def fees_list(request):
    fees = Fee.objects.select_related('student').order_by('-paid_on')

    # ===== analytics =====
    total_collected = fees.aggregate(total=Sum('amount'))['total'] or 0
    total_transactions = fees.count()

    payment_methods = (
        fees.values('payment_method')
        .annotate(count=Count('id'))
        .order_by('-count')
    )

    context = {
        'fees': fees[:10],  # recent payments
        'total_collected': total_collected,
        'total_transactions': total_transactions,
        'payment_methods': payment_methods,
    }

