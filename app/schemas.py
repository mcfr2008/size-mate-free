from datetime import date
from typing import Literal

from pydantic import BaseModel, Field


class RecommendationRequest(BaseModel):
    gender: Literal["men", "women", "unisex", "kids"] = "unisex"
    unit: Literal["cm", "inch", "mm"] = "cm"
    measurements: dict[str, float]
    brand_id: int
    category: Literal["tops", "pants", "dress", "shoes"]
    fit_preference: Literal["slim", "regular", "loose"] = "regular"


class FeedbackRequest(BaseModel):
    brand_id: int
    size_label: str
    fit_result: Literal["too_small", "fits", "too_large"]
