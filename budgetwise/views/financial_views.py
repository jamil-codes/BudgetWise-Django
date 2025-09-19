from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from decimal import Decimal
import datetime
from ..models import FinancialSnapshot

# =====================================================
# =====================================================
# ============= Financial Snapshots ===================
# =====================================================
# =====================================================


@login_required(login_url='/login')
def financial_snapshots(request):
    snapshots = FinancialSnapshot.objects.filter(
        user=request.user).order_by("-recorded_at", "-id")

    return render(request, "budgetwise/snapshots/snapshots.html", {
        "snapshots": snapshots
    })


@login_required(login_url='/login')
def add_snapshot(request):
    if request.method == "POST":
        cash = request.POST.get("cash")
        inventory = request.POST.get("inventory_value")
        date = request.POST.get("date")

        errors = []

        old = request.POST

        if not cash or not inventory or not date:
            errors.append("All Fields are Required")
        try:
            cash = Decimal(cash)
            inventory = Decimal(inventory)
            if cash < 0 or inventory < 0:
                errors.append("Cash and inventory must be non-negative.")
        except Exception:
            errors.append("Invalid numeric values.")

        try:
            recorded_at = datetime.datetime.strptime(date, "%Y-%m-%d")
        except Exception:
            errors.append("Invalid Date Format.")

        if errors:
            return render(request, "budgetwise/snapshots/add_snapshot.html", {
                "errors": errors,
                "old": old,
                "today": datetime.date.today()
            })

        total = cash + inventory
        FinancialSnapshot.objects.create(
            user=request.user,
            cash=cash,
            inventory_value=inventory,
            total_balance=total,
            recorded_at=recorded_at
        )

        return redirect("budgetwise:financial_snapshots")

    return render(request, "budgetwise/snapshots/add_snapshot.html", {
        "today": datetime.date.today()
    })


@login_required(login_url='/login')
def delete_snapshot(request, id):
    snapshot = get_object_or_404(FinancialSnapshot, id=id, user=request.user)

    if request.method == "POST":
        snapshot.delete()
        messages.success(request, "Snapshot deleted successfully.")
        return redirect("budgetwise:financial_snapshots")

    return render(request, "budgetwise/snapshots/delete_snapshot.html", {"snapshot": snapshot})
