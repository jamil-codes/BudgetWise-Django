from django.urls import path
from .views import views, auth_views, expense_views, financial_views

app_name = "budgetwise"
urlpatterns = [
    path("", views.index, name="index"),


    # ============== Financial Snapshots ==============
    path("snapshots", financial_views.financial_snapshots,
         name="financial_snapshots"),

    path("add_snapshot", financial_views.add_snapshot,
         name="add_snapshot"),

    path("delete_snapshot/<int:id>", financial_views.delete_snapshot,
         name="delete_snapshot"),


    # ================= Expenses =================
    path("expenses", expense_views.expenses, name="expenses"),
    path("addexpense", expense_views.add_expense, name="addexpense"),
    path("deleteexpense/<int:id>",
         expense_views.delete_expense, name="deleteexpense"),


    # ================== Auth ==================
    path("login", auth_views.login_view, name="login"),
    path("register", auth_views.register_view, name="register"),
    path("logout", auth_views.logout_view, name="logout")
]
