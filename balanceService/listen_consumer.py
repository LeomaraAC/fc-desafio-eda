import time
from pkg.kafka.consumer import KafkaConsumer
from dao.balance_dao import BalanceDao
from usecase.save_balance_usecase import SaveBalanceUsecase
from dto.input_save_balance_updated_dto import InputSaveBalanceUpdatedDto
import environment

def process_balance_updated(message):
    """
    Processa mensagens de atualização de saldo do Kafka
    
    Args:
        message (dict): Mensagem recebida do Kafka
    """
    try:
        # Converte a mensagem em DTO
        print(f"📩 Mensagem recebida: {message}", flush=True)
        # input_dto = InputSaveBalanceUpdatedDto.from_dict(message)
        
        # # Salva o saldo usando o UseCase
        # balance_dao = BalanceDao()
        # save_balance_usecase = SaveBalanceUsecase(balance_dao)
        # save_balance_usecase.execute(input_dto)
        
        # print(f"✅ Saldo processado com sucesso: {input_dto}")
    except Exception as e:
        print(f"❌ Erro ao processar mensagem: {e}", flush=True)

def main():
    """Função principal que inicia o consumer"""
    print("=" * 60)
    print("🚀 Balance Service - Kafka Consumer")
    print("=" * 60)
    print(f"📡 Conectando ao Kafka: {environment.KAFKA_BOOTSTRAP_SERVERS}")
    print(f"📂 Tópico: {environment.KAFKA_TOPIC_BALANCE_UPDATED}")
    print(f"👥 Group ID: {environment.KAFKA_GROUP_ID}")
    print("=" * 60)
    
    # Aguarda alguns segundos para garantir que o Kafka está pronto
    print("⏳ Aguardando Kafka inicializar...", flush=True)
    time.sleep(10)
    
    # Inicializa o consumer
    topics = [environment.KAFKA_TOPIC_BALANCE_UPDATED]
    consumer = KafkaConsumer(topics)
    
    # Inicia o consumo de mensagens
    consumer.consume(SaveBalanceUsecase.execute)

if __name__ == "__main__":
    main()
