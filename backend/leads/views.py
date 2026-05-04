from django.shortcuts import render
from django.db.models import Count
from .models import Lead


def leads_dashboard(request):
    # 🔥 KPIs
    total_leads = Lead.objects.count()
    converted = Lead.objects.filter(status="converted").count()
    pending = Lead.objects.exclude(status__in=["converted", "lost"]).count()

    recent_leads = Lead.objects.order_by("-enquiry_date")[:15]

    conversion_rate = 0
    if total_leads > 0:
        conversion_rate = round((converted / total_leads) * 100, 2)

    # 🔥 Status distribution for pie chart
    status_data = (
        Lead.objects.values("status")
        .annotate(count=Count("id"))
        .order_by()
    )

    status_labels = [x["status"] for x in status_data]
    status_counts = [x["count"] for x in status_data]

    context = {
        "total_leads": total_leads,
        "converted": converted,
        "pending": pending,
        "conversion_rate": conversion_rate,
        "status_labels": status_labels,
        "status_counts": status_counts,
        "recent_leads": recent_leads,
    }

    return render(request, "leads/leads_dashboard.html", context)