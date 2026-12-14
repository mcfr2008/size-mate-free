from django.db import models


class Brand(models.Model):
    name = models.CharField(max_length=255, unique=True)
    origin_region = models.CharField(max_length=32)
    fit_note = models.TextField(blank=True, null=True)
    logo_url = models.CharField(max_length=512, blank=True, null=True)

    class Meta:
        db_table = "brands"

    def __str__(self) -> str:
        return self.name


class SizeChart(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="charts")
    category = models.CharField(max_length=32)
    gender = models.CharField(max_length=32)
    region = models.CharField(max_length=32)
    measurement_type = models.CharField(max_length=32)
    garment_ease_cm = models.DecimalField(max_digits=4, decimal_places=1, default=0)
    source_type = models.CharField(max_length=32)
    source_url = models.CharField(max_length=2048)
    effective_date = models.DateField()
    version = models.IntegerField(default=1)
    status = models.CharField(max_length=32)
    priority = models.IntegerField(default=0)

    class Meta:
        db_table = "size_charts"


class SizeChartRow(models.Model):
    chart = models.ForeignKey(
        SizeChart,
        on_delete=models.CASCADE,
        related_name="rows",
        db_column="size_chart_id",
    )
    size_label = models.CharField(max_length=128)
    sort_order = models.IntegerField()

    class Meta:
        db_table = "size_chart_rows"


class SizeMeasurement(models.Model):
    row = models.ForeignKey(
        SizeChartRow,
        on_delete=models.CASCADE,
        related_name="measurements",
        db_column="row_id",
    )
    measure_key = models.CharField(max_length=64)
    min_value = models.DecimalField(max_digits=10, decimal_places=2)
    max_value = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = "size_measurements"


class SizeConversion(models.Model):
    category = models.CharField(max_length=32)
    gender = models.CharField(max_length=32)
    base_key = models.DecimalField(max_digits=10, decimal_places=2)
    us = models.CharField(max_length=32)
    uk = models.CharField(max_length=32)
    eu = models.CharField(max_length=32)
    jp = models.CharField(max_length=32)
    kr = models.CharField(max_length=32)
    cn = models.CharField(max_length=32)

    class Meta:
        db_table = "size_conversions"