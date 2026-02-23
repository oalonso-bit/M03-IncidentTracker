FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1
WORKDIR /code
# Instal·lem el driver de postgres ja compilat (psycopg2-binary) per evitar el GCC
RUN pip install --no-cache-dir django psycopg2-binary dj-database-url
COPY . /code/
EXPOSE 8000

