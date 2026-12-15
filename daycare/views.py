from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Count, Sum
from .models import Child, Attendance, DaycarePlan, Booking
from .forms import ChildForm, BookingForm, AttendanceForm

def home(request):
    plans = DaycarePlan.objects.filter(is_available=True)
    return render(request, "home.html", {"plans": plans})

def is_admin(user):
    return user.is_authenticated and user.is_staff

@login_required
def dashboard(request):
    if request.user.is_staff:
        context = {
            "is_admin": True,
            "children_count": Child.objects.count(),
            "active_children": Child.objects.filter(is_active=True).count(),
            "parents_count": __import__("django.contrib.auth.models", fromlist=["User"]).User.objects.filter(is_staff=False).count(),
            "booking_count": Booking.objects.count(),
            "pending_count": Booking.objects.filter(status="Pending").count(),
            "approved_count": Booking.objects.filter(status="Approved").count(),
            "recent_bookings": Booking.objects.select_related("child", "parent", "plan").order_by("-created_at")[:8],
        }
    else:
        my_children = Child.objects.filter(parent=request.user, is_active=True)
        context = {"is_admin": False, "children": my_children,
                   "bookings": Booking.objects.filter(parent=request.user).select_related("child", "plan").order_by("-created_at"),
                   "attendance_count": Attendance.objects.filter(child__in=my_children).count()}
    return render(request, "daycare/dashboard.html", context)

@login_required
def child_list(request):
    qs = Child.objects.all() if request.user.is_staff else Child.objects.filter(parent=request.user, is_active=True)
    return render(request, "daycare/child_list.html", {"children": qs.select_related("parent")})

@login_required
def child_create(request):
    form = ChildForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        child = form.save(commit=False)
        child.parent = request.user
        child.save()
        messages.success(request, "Child details saved.")
        return redirect("child_list")
    return render(request, "daycare/form.html", {"form": form, "heading": "Add your child"})

@login_required
def booking_create(request):
    form = BookingForm(request.POST or None)
    form.fields["child"].queryset = Child.objects.filter(parent=request.user, is_active=True)
    form.fields["plan"].queryset = DaycarePlan.objects.filter(is_available=True)
    if request.method == "POST" and form.is_valid():
        booking = form.save(commit=False)
        booking.parent = request.user
        booking.monthly_price = (booking.plan.monthly_price_with_food if booking.food_option == "With food" else booking.plan.monthly_price_without_food)
        booking.status = "Pending"
        booking.save()
        messages.success(request, "Booking request submitted. It is pending admin approval.")
        return redirect("dashboard")
    return render(request, "daycare/form.html", {"form": form, "heading": "Book a daycare plan"})

@login_required
def attendance_list(request):
    qs = Attendance.objects.select_related("child")
    if not request.user.is_staff: qs = qs.filter(child__parent=request.user, child__is_active=True)
    return render(request, "daycare/attendance_list.html", {"records": qs})

@login_required
@user_passes_test(is_admin)
def attendance_create(request):
    form = AttendanceForm(request.POST or None)
    form.fields["child"].queryset = Child.objects.filter(is_active=True)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Attendance saved.")
        return redirect("attendance_list")
    return render(request, "daycare/form.html", {"form": form, "heading": "Mark attendance"})

@login_required
@user_passes_test(is_admin)
def booking_update(request, pk, status):
    booking = get_object_or_404(Booking, pk=pk)
    if status in ["Approved", "Rejected"]:
        booking.status = status
        booking.save()
        messages.success(request, f"Booking {status.lower()}.")
    return redirect("dashboard")

@login_required
@user_passes_test(is_admin)
def child_status(request, pk):
    child = get_object_or_404(Child, pk=pk)
    if request.method == "POST":
        child.is_active = not child.is_active
        child.save()
        messages.success(request, "Child status updated. Previous records are retained.")
    return redirect("child_list")
