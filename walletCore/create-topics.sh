#!/bin/bash
# Iniciar o Kafka em segundo plano
/etc/confluent/docker/run &

# Aguardar até que o Kafka esteja pronto
echo "Esperando Kafka iniciar..."
until nc -z -v -w30 kafka 29092
do
  echo "Esperando Kafka..."
  sleep 5
done

echo "Criando os tópicos..."

# Cria tópicos (altere os nomes e configurações conforme necessário)
kafka-topics --create --topic transactions --partitions 1 --replication-factor 1 --bootstrap-server kafka:29092
kafka-topics --create --topic balances --partitions 1 --replication-factor 1 --bootstrap-server kafka:29092

# Confirma os tópicos criados
echo "Tópicos criados:"
kafka-topics --list --bootstrap-server kafka:29092
wait
