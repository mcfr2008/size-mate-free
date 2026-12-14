from django.db import migrations, models


def set_garment_ease(apps, schema_editor):
    SizeChart = apps.get_model("sizemate", "SizeChart")
    SizeChart.objects.filter(measurement_type="garment").update(garment_ease_cm=4.0)


class Migration(migrations.Migration):
    dependencies = [
        ("sizemate", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="sizechart",
            name="garment_ease_cm",
            field=models.DecimalField(decimal_places=1, default=0, max_digits=4),
        ),
        migrations.RunPython(set_garment_ease, migrations.RunPython.noop),
    ]