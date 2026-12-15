from django.db import models
from django.contrib.auth.models import User

class Child(models.Model):
    AGE_GROUPS = [("Infant", "Infant (0-1 year)"), ("Toddler", "Toddler (1-3 years)"), ("Preschool", "Preschool (3-5 years)")]
    parent = models.ForeignKey(User, on_delete=models.CASCADE, related_name="children")
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    age_group = models.CharField(max_length=20, choices=AGE_GROUPS)
    emergency_contact = models.CharField(max_length=20)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.name

class DaycarePlan(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    start_time = models.TimeField()
    end_time = models.TimeField()
    monthly_price_without_food = models.DecimalField(max_digits=8, decimal_places=2)
    monthly_price_with_food = models.DecimalField(max_digits=8, decimal_places=2)
    is_available = models.BooleanField(default=True)
    def __str__(self): return self.name

class Booking(models.Model):
    STATUS = [("Pending", "Pending"), ("Approved", "Approved"), ("Rejected", "Rejected")]
    FOOD = [("With food", "With food"), ("Without food", "Without food")]
    parent = models.ForeignKey(User, on_delete=models.CASCADE, related_name="daycare_bookings")
    child = models.ForeignKey(Child, on_delete=models.CASCADE, related_name="bookings")
    plan = models.ForeignKey(DaycarePlan, on_delete=models.PROTECT, related_name="bookings")
    food_option = models.CharField(max_length=20, choices=FOOD)
    monthly_price = models.DecimalField(max_digits=8, decimal_places=2)
    start_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.child.name} - {self.plan.name} ({self.status})"

class Attendance(models.Model):
    STATUS_CHOICES = [("Present", "Present"), ("Absent", "Absent")]
    child = models.ForeignKey(Child, on_delete=models.CASCADE, related_name="attendance_records")
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="Present")
    note = models.CharField(max_length=200, blank=True)
    class Meta: ordering = ["-date"]
    def __str__(self): return f"{self.child.name} - {self.date} - {self.status}"
