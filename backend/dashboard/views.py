from django.shortcuts import render
from students.models import Student
from fees.models import Fee
from expenses.models import Expense
from leads.models import Lead
from django.db.models import Count, Sum

def dashboard_home(request):
    total_students = Student.objects.count()

    total_fees = Fee.objects.aggregate(total=Sum('amount'))['total'] or 0
    total_expenses = Expense.objects.aggregate(total=Sum('amount'))['total'] or 0

    net_profit = total_fees - total_expenses
    jee_students = Student.objects.filter(focus='JEE').count()
    board_students = Student.objects.filter(focus='BOARDS').count()
    recent_fees = Fee.objects.order_by('-paid_on')[:5]
    recent_expenses = Expense.objects.order_by('-spent_on')[:5]

    # ======================
    # ⭐ LEADS (NEW)
    # ======================
    total_leads = Lead.objects.count()
    converted_leads = Lead.objects.filter(status="converted").count()

    conversion_rate = 0
    if total_leads > 0:
        conversion_rate = round((converted_leads / total_leads) * 100, 2)

    # chart data
    leads_status = (
        Lead.objects.values("status")
        .annotate(count=Count("id"))
        .order_by()
    )

    leads_labels = [x["status"] for x in leads_status]
    leads_counts = [x["count"] for x in leads_status]

    context = {
        'total_students': total_students,
        'total_fees': total_fees,
        'total_expenses': total_expenses,
        'net_profit': net_profit,
        'recent_fees': recent_fees,
        'recent_expenses': recent_expenses,
        'jee_students': jee_students,
        'board_students': board_students,

        # ⭐ NEW
        "total_leads": total_leads,
        "converted_leads": converted_leads,
        "conversion_rate": conversion_rate,
        "leads_labels": leads_labels,
        "leads_counts": leads_counts,
    }

    return render(request, 'dashboard/dashboard_home.html', context)