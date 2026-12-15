from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings
class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name="Child", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("name", models.CharField(max_length=100)), ("date_of_birth", models.DateField()),
            ("age_group", models.CharField(choices=[("Infant","Infant (0-1 year)"),("Toddler","Toddler (1-3 years)"),("Preschool","Preschool (3-5 years)")], max_length=20)),
            ("emergency_contact", models.CharField(max_length=20)), ("created_at", models.DateTimeField(auto_now_add=True)),
            ("parent", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="children", to=settings.AUTH_USER_MODEL)),
        ]),
        migrations.CreateModel(name="Attendance", fields=[
            ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
            ("date", models.DateField()), ("status", models.CharField(choices=[("Present","Present"),("Absent","Absent")], default="Present", max_length=10)),
            ("note", models.CharField(blank=True, max_length=200)),
            ("child", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="attendance_records", to="daycare.child")),
        ], options={"ordering":["-date"]}),
    ]
