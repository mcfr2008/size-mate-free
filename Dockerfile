FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml .
RUN pip install --no-cache-dir .
COPY . .
RUN python manage.py migrate --noinput && python manage.py seed_db
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]