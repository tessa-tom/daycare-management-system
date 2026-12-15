from django import forms
from .models import Child, Booking, Attendance
class ChildForm(forms.ModelForm):
    class Meta:
        model = Child
        fields = ["name", "date_of_birth", "age_group", "emergency_contact"]
        widgets = {"date_of_birth": forms.DateInput(attrs={"type": "date"})}
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ["child", "plan", "food_option", "start_date"]
        widgets = {"start_date": forms.DateInput(attrs={"type": "date"})}
class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ["child", "date", "status", "note"]
        widgets = {"date": forms.DateInput(attrs={"type": "date"})}
