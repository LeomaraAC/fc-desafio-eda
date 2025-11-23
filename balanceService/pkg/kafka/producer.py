from confluent_kafka import Producer
import json
import environment

class KafkaProducer:
    def __init__(self):
        """Inicializa o producer Kafka"""
        self.producer = Producer({
            'bootstrap.servers': environment.KAFKA_BOOTSTRAP_SERVERS
        })
        print("✅ Kafka Producer inicializado")

    def produce(self, topic, message):
        """
        Produz uma mensagem para um tópico específico
        
        Args:
            topic (str): Nome do tópico
            message (dict): Mensagem a ser enviada
        """
        try:
            message_json = json.dumps(message)
            self.producer.produce(topic, value=message_json.encode('utf-8'))
            self.producer.flush()
            print(f"📤 Mensagem enviada para o tópico '{topic}': {message}")
        except Exception as e:
            print(f"❌ Erro ao produzir mensagem: {e}")
            raise
