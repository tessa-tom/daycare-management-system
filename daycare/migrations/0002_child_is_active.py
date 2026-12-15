from django.db import migrations, models
class Migration(migrations.Migration):
    dependencies = [("daycare", "0001_initial")]
    operations = [migrations.AddField(model_name="child", name="is_active", field=models.BooleanField(default=True))]
