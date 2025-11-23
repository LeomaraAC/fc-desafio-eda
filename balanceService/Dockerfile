FROM python:3.9-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir Flask psycopg2-binary confluent-kafka

EXPOSE 5000

CMD ["flask", "run", "--host=0.0.0.0"]
