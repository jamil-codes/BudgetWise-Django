from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class User(AbstractUser):
    full_name = models.CharField(max_length=128, blank=True)

    def __str__(self):
        return f'{self.full_name}  @{self.username}'

    def save(self, *args, **kwargs):
        if not self.full_name or not self.full_name.strip():
            self.full_name = self.username.capitalize()
        super().save(*args, **kwargs)


class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = "Categories"


class Expense(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    amount = models.DecimalField(max_digits=20, decimal_places=2)
    date = models.DateField(default=timezone.now)
    notes = models.TextField(blank=True)
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.title} - Rs. {self.amount}"


class FinancialSnapshot(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    cash = models.DecimalField(max_digits=20, decimal_places=2)
    inventory_value = models.DecimalField(max_digits=20, decimal_places=2)
    total_balance = models.DecimalField(max_digits=20, decimal_places=2)
    recorded_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ["-recorded_at"]

    def __str__(self):
        return f"{self.user.username} @ {self.recorded_at.strftime('%d-%m-%Y')} - Total: Rs. {self.total_balance}"
