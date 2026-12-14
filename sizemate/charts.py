from django.db.models import Case, IntegerField, Value, When

from sizemate.models import SizeChart


def pick_verified_chart(*, brand_id: int, category: str, gender: str) -> SizeChart | None:
    allowed_genders = [gender, "unisex"]
    if gender == "unisex":
        allowed_genders.append("men")

    return (
        SizeChart.objects.filter(
            brand_id=brand_id,
            category=category,
            status="verified",
            gender__in=allowed_genders,
        )
        .annotate(
            gender_rank=Case(
                When(gender=gender, then=Value(2)),
                When(gender="unisex", then=Value(1)),
                default=Value(0),
                output_field=IntegerField(),
            )
        )
        .order_by("-gender_rank", "-priority")
        .first()
    )