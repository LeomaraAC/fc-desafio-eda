import os

# Database Configuration
DB_HOST = os.getenv('DB_HOST', 'postgres-balance')
DB_PORT = os.getenv('DB_PORT', '5432')
DB_NAME = os.getenv('DB_NAME', 'balance_service')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD', '1234')

# Kafka Configuration
KAFKA_BOOTSTRAP_SERVERS = os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'kafka:29092')
KAFKA_GROUP_ID = os.getenv('KAFKA_GROUP_ID', 'balance-service')
KAFKA_TOPIC_BALANCE_UPDATED = os.getenv('KAFKA_TOPIC_BALANCE_UPDATED', 'balances')
