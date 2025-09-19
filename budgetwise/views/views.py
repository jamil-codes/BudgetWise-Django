from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from ..models import FinancialSnapshot, Expense
from django.db.models import Sum
from datetime import date


@login_required(login_url='/login')
def index(request):
    user = request.user

    # Fetch up to two most recent snapshots
    snapshots = list(
        FinancialSnapshot.objects
        .filter(user=user)
        .order_by("-recorded_at")[:2]
    )
    last_snapshot = snapshots[0] if snapshots else None
    prev_snapshot = snapshots[1] if len(snapshots) == 2 else None

    current_expenses = 0
    income = None
    net = None
    period_start = None
    period_end = date.today()

    if last_snapshot:
        period_start = last_snapshot.recorded_at.date()

        if prev_snapshot:
            period_end = prev_snapshot.recorded_at.date()

            # Expenses between previous and last snapshot
            expenses_qs = Expense.objects.filter(
                user=user,
                date__gt=period_end,
                date__lte=period_start
            )
            current_expenses = expenses_qs.aggregate(
                total=Sum("amount"))["total"] or 0

            income = (
                last_snapshot.total_balance
                - prev_snapshot.total_balance
                + current_expenses
            )
            net = income - current_expenses
        else:
            # First snapshot only: show total expenses up to that date
            current_expenses = Expense.objects.filter(
                user=user,
                date__gte=period_start
            ).aggregate(total=Sum("amount"))["total"] or 0
            net = -current_expenses  # net = income - expenses → income is unknown, net = -expenses

    # For UI additions (optional, already in template plan)
    recent_snapshots = FinancialSnapshot.objects.filter(
        user=user).order_by('-recorded_at')[:3]

    top_expenses = []

    if last_snapshot:
        start_date = prev_snapshot.recorded_at.date() if prev_snapshot else None
        end_date = last_snapshot.recorded_at.date()

        if start_date:
            expense_filter = {
                "user": user,
                "date__lte": end_date,
                "date__gte": start_date
            }
        else:
            expense_filter = {
                "user": user,
                "date__gte": end_date
            }

        top_expenses = Expense.objects.filter(
            **expense_filter).order_by("-amount")[:5]

    context = {
        "last_snapshot": last_snapshot,
        "prev_snapshot": prev_snapshot,
        "period_start": period_start,
        "period_end": period_end,
        "current_expenses": current_expenses,
        "income": income,
        "net": net,
        "recent_snapshots": recent_snapshots,
        "top_expenses": top_expenses,
    }

    return render(request, "budgetwise/index.html", context)
