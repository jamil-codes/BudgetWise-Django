from datetime import date
from ..models import Expense, Category
from collections import defaultdict
from django.contrib import messages
import datetime
from django.shortcuts import render, redirect, get_object_or_404, reverse
from ..models import Expense, Category
from django.contrib.auth.decorators import login_required

# =====================================================
# =====================================================
# ================== Expenses =========================
# =====================================================
# =====================================================


@login_required(login_url='/login')
def expenses(request):
    expenses = Expense.objects.filter(
        user=request.user).order_by('-date', '-id')

    # Group expenses by year-month and calculate monthly totals
    grouped_expenses = defaultdict(list)
    monthly_totals = {}

    for exp in expenses:
        key = exp.date.strftime('%Y-%m')
        grouped_expenses[key].append(exp)
        monthly_totals[key] = monthly_totals.get(key, 0) + exp.amount

    today = date.today()
    current_month_key = today.strftime('%Y-%m')
    current_month_total = monthly_totals.get(current_month_key, 0)

    return render(request, "budgetwise/expenses/expenses.html", {
        "grouped_expenses": dict(grouped_expenses),
        "monthly_totals": monthly_totals,
        "current_month_total": current_month_total,
        "categories": Category.objects.all(),
    })


@login_required(login_url='/login')
def add_expense(request):
    errors = []

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        amount = request.POST.get("amount", "").strip()
        date = request.POST.get("date", "").strip()
        category_name = request.POST.get("category", "").strip()
        notes = request.POST.get("notes", "").strip()

        # Basic Validation
        if not title:
            errors.append("Title is required.")
        if not amount:
            errors.append("Amount is required.")
        else:
            try:
                amount = float(amount)
                if amount <= 0:
                    errors.append("Amount must be greater than zero.")
            except ValueError:
                errors.append("Invalid amount entered.")

        try:
            date_obj = datetime.datetime.strptime(date, "%Y-%m-%d").date()
        except ValueError:
            errors.append("Invalid date format.")

        # Category: optional, but handle creation if not empty
        category = None
        if category_name:
            category, created = Category.objects.get_or_create(
                name=category_name)

        # If no errors, save to DB
        if not errors:
            Expense.objects.create(
                user=request.user,
                title=title,
                amount=amount,
                date=date_obj,
                notes=notes,
                category=category
            )
            # Replace with your expenses list URL name
            return redirect("budgetwise:expenses")

        # If there are errors, re-render form with data and errors
        return render(request, "budgetwise/expenses/addexpense.html", {
            "today": datetime.date.today(),
            "errors": errors,
            "categories": Category.objects.all(),
            "old": request.POST
        })

    # GET request
    return render(request, "budgetwise/expenses/addexpense.html", {
        "today": datetime.date.today(),
        "categories": Category.objects.all()
    })


@login_required(login_url='/login')
def delete_expense(request, id):
    try:
        expense = get_object_or_404(Expense, id=id, user=request.user)

        if not expense:
            return redirect("budgetwise:expenses")

        if request.method == "POST":
            expense.delete()
            messages.success(request, "Expense deleted successfully.")
            return redirect("budgetwise:expenses")

        # Optional: For GET requests, show a confirmation or redirect
        return render(request, "budgetwise/expenses/deleteexpense.html", {
            "expense": expense
        })
    except Exception:
        return redirect("budgetwise:expenses")
