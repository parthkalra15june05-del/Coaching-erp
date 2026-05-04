from django.shortcuts import render
from django.db.models import Sum, Count
from .models import Expense


def expenses_list(request):
    expenses_qs = Expense.objects.all().order_by('-spent_on')

    # ===== analytics =====
    total_spent = expenses_qs.aggregate(total=Sum('amount'))['total'] or 0
    total_entries = expenses_qs.count()

    # group by title/category
    category_breakdown = (
        expenses_qs.values('title')
        .annotate(total=Sum('amount'), count=Count('id'))
        .order_by('-total')
    )

    context = {
        'expenses': expenses_qs,
        'total_spent': total_spent,
        'total_entries': total_entries,
        'category_breakdown': category_breakdown,
    }

    return render(request, 'expenses/expenses_list.html', context)