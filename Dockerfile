FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends tesseract-ocr tesseract-ocr-tha \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY pyproject.toml constraints.txt ./
RUN pip install --no-cache-dir -c constraints.txt .
COPY . .
RUN python manage.py migrate --noinput \
    && python manage.py seed_db \
    && python manage.py collectstatic --noinput

# Set after the build steps: the running server requires
# DJANGO_SECRET_KEY and DJANGO_ALLOWED_HOSTS.
ENV DJANGO_DEBUG=0
RUN useradd --system --no-create-home app
USER app
EXPOSE 8000
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2"]
