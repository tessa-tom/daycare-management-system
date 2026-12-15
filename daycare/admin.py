from django.contrib import admin
from .models import Child, Attendance, DaycarePlan, Booking
@admin.register(Child)
class ChildAdmin(admin.ModelAdmin):
    list_display = ("name", "parent", "age_group", "is_active")
    list_filter = ("age_group", "is_active")
    search_fields = ("name", "parent__username")
@admin.register(DaycarePlan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ("name", "start_time", "end_time", "monthly_price_without_food", "monthly_price_with_food", "is_available")
    list_filter = ("is_available",)
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("child", "parent", "plan", "food_option", "monthly_price", "status", "start_date")
    list_filter = ("status", "food_option", "plan")
    search_fields = ("child__name", "parent__username")
@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ("child", "date", "status")
    list_filter = ("date", "status")
