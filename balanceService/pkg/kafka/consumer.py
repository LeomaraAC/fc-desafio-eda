from confluent_kafka import Consumer
import json
import environment

class KafkaConsumer:
    def __init__(self, topics):
        """
        Inicializa o consumer Kafka
        
        Args:
            topics (list): Lista de tópicos para consumir
        """
        self.topics = topics
        self.consumer = Consumer({
            'bootstrap.servers': environment.KAFKA_BOOTSTRAP_SERVERS,
            'group.id': environment.KAFKA_GROUP_ID,
            'auto.offset.reset': 'earliest',
            'enable.auto.commit': True
        })
        self.consumer.subscribe(self.topics)
        print(f"✅ Kafka Consumer inicializado para os tópicos: {self.topics}")

    def consume(self, callback):
        """
        Consome mensagens do Kafka e executa callback para cada mensagem
        
        Args:
            callback (function): Função a ser executada para cada mensagem recebida
        """
        print("🎧 Aguardando mensagens do Kafka...", flush=True)
        try:
            while True:
                msg = self.consumer.poll(1.0)

                if msg is None:
                    continue
                
                if msg.error():
                    print(f"❌ Erro no Consumer: {msg.error()}", flush=True)
                    continue

                try:
                    # Decodifica a mensagem
                    message_value = msg.value().decode('utf-8')
                    message_data = json.loads(message_value)
                    
                    print(f"📨 Mensagem recebida do tópico '{msg.topic()}': {message_data}", flush=True)
                    
                    # Executa o callback com os dados da mensagem
                    callback(message_data)
                    
                except json.JSONDecodeError as e:
                    print(f"❌ Erro ao decodificar JSON: {e}", flush=True)
                except Exception as e:
                    print(f"❌ Erro ao processar mensagem: {e}", flush=True)

        except KeyboardInterrupt:
            print("\n⚠️  Consumer interrompido pelo usuário", flush=True)
        finally:
            self.consumer.close()
            print("🔌 Kafka Consumer fechado", flush=True)
