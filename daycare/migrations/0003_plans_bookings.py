from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings
class Migration(migrations.Migration):
    dependencies = [("daycare", "0002_child_is_active"), migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="DaycarePlan", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("name", models.CharField(max_length=100)), ("description", models.TextField(blank=True)),
            ("start_time", models.TimeField()), ("end_time", models.TimeField()),
            ("monthly_price_without_food", models.DecimalField(decimal_places=2, max_digits=8)),
            ("monthly_price_with_food", models.DecimalField(decimal_places=2, max_digits=8)),
            ("is_available", models.BooleanField(default=True)),
        ]),
        migrations.CreateModel(name="Booking", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("food_option", models.CharField(choices=[("With food","With food"),("Without food","Without food")], max_length=20)),
            ("monthly_price", models.DecimalField(decimal_places=2, max_digits=8)),
            ("start_date", models.DateField()), ("status", models.CharField(choices=[("Pending","Pending"),("Approved","Approved"),("Rejected","Rejected")], default="Pending", max_length=10)),
            ("created_at", models.DateTimeField(auto_now_add=True)),
            ("child", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="bookings", to="daycare.child")),
            ("parent", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="daycare_bookings", to=settings.AUTH_USER_MODEL)),
            ("plan", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="bookings", to="daycare.daycareplan")),
        ]),
    ]
