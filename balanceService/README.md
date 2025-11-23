# Balance Service

Microsserviço responsável por armazenar e consultar saldos de contas.

## Funcionalidades

- Consumir eventos de atualização de saldo do Kafka
- Armazenar saldos no PostgreSQL
- Fornecer API REST para consulta de saldos

## Tecnologias

- Python 3.9
- Flask
- PostgreSQL
- Kafka (confluent-kafka)

## Endpoints

### GET /balance/{account_id}

Retorna o saldo de uma conta específica.

**Response:**
```json
{
    "account_id": "uuid",
    "balance": 100.50
}
```

## Estrutura

```
balanceService/
├── app.py                      # Aplicação Flask
├── listen_consumer.py          # Consumer Kafka
├── environment.py              # Variáveis de ambiente
├── controller/                 # Controllers
├── usecase/                    # Casos de uso
├── dao/                        # Data Access Objects
├── dto/                        # Data Transfer Objects
├── exception/                  # Exceções customizadas
└── pkg/                        # Pacotes auxiliares
    ├── kafka/                  # Cliente Kafka
    └── postgresql/             # Conexão PostgreSQL
```
