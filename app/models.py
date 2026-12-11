from datetime import date

from sqlalchemy import Date, ForeignKey, Integer, Numeric, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Brand(Base):
    __tablename__ = "brands"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String, unique=True)
    origin_region: Mapped[str] = mapped_column(String)
    fit_note: Mapped[str | None] = mapped_column(Text, nullable=True)
    logo_url: Mapped[str | None] = mapped_column(String, nullable=True)

    charts: Mapped[list["SizeChart"]] = relationship(back_populates="brand")


class SizeChart(Base):
    __tablename__ = "size_charts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    brand_id: Mapped[int] = mapped_column(ForeignKey("brands.id"))
    category: Mapped[str] = mapped_column(String)
    gender: Mapped[str] = mapped_column(String)
    region: Mapped[str] = mapped_column(String)
    measurement_type: Mapped[str] = mapped_column(String)
    source_type: Mapped[str] = mapped_column(String)
    source_url: Mapped[str] = mapped_column(String)
    effective_date: Mapped[date] = mapped_column(Date)
    version: Mapped[int] = mapped_column(Integer, default=1)
    status: Mapped[str] = mapped_column(String)
    priority: Mapped[int] = mapped_column(Integer, default=0)

    brand: Mapped["Brand"] = relationship(back_populates="charts")
    rows: Mapped[list["SizeChartRow"]] = relationship(back_populates="chart")


class SizeChartRow(Base):
    __tablename__ = "size_chart_rows"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    size_chart_id: Mapped[int] = mapped_column(ForeignKey("size_charts.id"))
    size_label: Mapped[str] = mapped_column(String)
    sort_order: Mapped[int] = mapped_column(Integer)

    chart: Mapped["SizeChart"] = relationship(back_populates="rows")
    measurements: Mapped[list["SizeMeasurement"]] = relationship(back_populates="row")


class SizeMeasurement(Base):
    __tablename__ = "size_measurements"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    row_id: Mapped[int] = mapped_column(ForeignKey("size_chart_rows.id"))
    measure_key: Mapped[str] = mapped_column(String)
    min_value: Mapped[float] = mapped_column(Numeric)
    max_value: Mapped[float] = mapped_column(Numeric)

    row: Mapped["SizeChartRow"] = relationship(back_populates="measurements")


class SizeConversion(Base):
    __tablename__ = "size_conversions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    category: Mapped[str] = mapped_column(String)
    gender: Mapped[str] = mapped_column(String)
    base_key: Mapped[float] = mapped_column(Numeric)
    us: Mapped[str] = mapped_column(String)
    uk: Mapped[str] = mapped_column(String)
    eu: Mapped[str] = mapped_column(String)
    jp: Mapped[str] = mapped_column(String)
    kr: Mapped[str] = mapped_column(String)
    cn: Mapped[str] = mapped_column(String)
