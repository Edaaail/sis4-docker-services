FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install flask psycopg2-binary gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
