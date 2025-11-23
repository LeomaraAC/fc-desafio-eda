# 💰 Wallet Core - Event Driven Architecture

![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![Kafka](https://img.shields.io/badge/Apache_Kafka-231F20?style=for-the-badge&logo=apache-kafka&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

Projeto desenvolvido como desafio do curso **Full Cycle**, módulo **EDA - Event Driven Architecture**. Sistema de carteira digital (wallet) implementado com arquitetura orientada a eventos utilizando microsserviços.

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Arquitetura](#-arquitetura)
- [Tecnologias](#-tecnologias)
- [Microsserviços](#-microsserviços)
- [Pré-requisitos](#-pré-requisitos)
- [Instalação e Execução](#-instalação-e-execução)
- [Uso da API](#-uso-da-api)
- [Eventos](#-eventos)
- [Estrutura do Projeto](#-estrutura-do-projeto)

## 🎯 Sobre o Projeto

O **Wallet Core** é um sistema de carteira digital que permite criar clientes, contas e realizar transações entre contas. O projeto foi desenvolvido seguindo os princípios de **Event Driven Architecture (EDA)**, onde os microsserviços se comunicam através de eventos assíncronos utilizando Apache Kafka.

### Principais Funcionalidades

- ✅ Criação de clientes
- ✅ Criação de contas vinculadas a clientes
- ✅ Realização de transações entre contas
- ✅ Consulta de saldo em tempo real
- ✅ Atualização automática de saldo via eventos

## 🏗️ Arquitetura

O projeto segue uma arquitetura de microsserviços orientada a eventos:

```
┌─────────────────┐         ┌──────────────┐         ┌──────────────────┐
│                 │         │              │         │                  │
│  Wallet Core    │────────▶│    Kafka     │────────▶│  Balance Service │
│   (Go)          │         │              │         │    (Python)      │
│                 │         │              │         │                  │
└────────┬────────┘         └──────────────┘         └────────┬─────────┘
         │                                                     │
         │                                                     │
    ┌────▼────┐                                           ┌────▼────┐
    │  MySQL  │                                           │PostgreSQL│
    └─────────┘                                           └──────────┘
```

### Fluxo de Eventos

1. **Wallet Core** processa transações e emite eventos
2. Eventos são publicados no **Kafka**
3. **Balance Service** consome os eventos
4. Saldos são atualizados automaticamente

## 🚀 Tecnologias

### Wallet Core (Go)
- **Golang** - Linguagem principal
- **MySQL** - Banco de dados transacional
- **Kafka** - Message broker para eventos
- **Clean Architecture** - Padrão arquitetural
- **Unit of Work** - Padrão para transações

### Balance Service (Python)
- **Python 3.9** - Linguagem principal
- **Flask** - Framework web
- **PostgreSQL** - Banco de dados de saldos
- **Kafka** - Consumer de eventos
- **Arquitetura em camadas** - Controller, UseCase, DAO

### Infraestrutura
- **Docker & Docker Compose** - Containerização
- **Zookeeper** - Coordenação do Kafka
- **Confluent Kafka** - Distribuição do Kafka

## 🧩 Microsserviços

### 1️⃣ Wallet Core (Porta 8080)

Microsserviço principal responsável por:
- Gerenciamento de clientes
- Gerenciamento de contas
- Processamento de transações
- Emissão de eventos de transação e atualização de saldo

**Endpoints:**
- `POST /clients` - Criar cliente
- `POST /accounts` - Criar conta
- `POST /transactions` - Criar transação

### 2️⃣ Balance Service (Porta 3003)

Microsserviço de consulta responsável por:
- Consumir eventos de saldo
- Armazenar saldos atualizados
- Fornecer API de consulta de saldos

**Endpoints:**
- `GET /balance/{account_id}` - Consultar saldo da conta

## 📦 Pré-requisitos

- [Docker](https://www.docker.com/get-started) >= 20.10
- [Docker Compose](https://docs.docker.com/compose/) >= 2.0
- Git

## 🔧 Instalação e Execução

### 1. Clone o repositório

```bash
git clone https://github.com/LeomaraAC/fc-desafio-eda.git
cd fc-desafio-eda
```

### 2. Inicie os containers

```bash
docker compose up -d
```

Este comando irá iniciar todos os serviços:
- ✅ MySQL (porta 3306)
- ✅ PostgreSQL (porta 5432)
- ✅ Zookeeper (porta 2181)
- ✅ Kafka (porta 9092)
- ✅ Wallet Core (porta 8080)
- ✅ Balance Service (porta 3003)
- ✅ Consumer (processamento de eventos)

### 3. Verifique os containers

```bash
docker compose ps
```

Todos os containers devem estar com status `Up`.

### 4. Aguarde a inicialização

Aguarde alguns segundos para que todos os serviços inicializem completamente, especialmente o Kafka.

## 📖 Uso da API

### Criar Cliente

```http
POST http://localhost:8080/clients
Content-Type: application/json

{
    "name": "João Silva",
    "email": "joao@email.com"
}
```

### Criar Conta

```http
POST http://localhost:8080/accounts
Content-Type: application/json

{
    "client_id": "uuid-do-cliente"
}
```

### Criar Transação

```http
POST http://localhost:8080/transactions
Content-Type: application/json

{
    "account_id_from": "uuid-conta-origem",
    "account_id_to": "uuid-conta-destino",
    "amount": 100.50
}
```

### Consultar Saldo

```http
GET http://localhost:3003/balance/{account_id}
```

**Exemplo de Resposta:**

```json
{
    "account_id": "0e93dd79-fb05-4582-8c91-e70cb7c56516",
    "balance": 899.90
}
```

## 📡 Eventos

### TransactionCreated

Emitido quando uma transação é criada com sucesso.

```json
{
    "Name": "TransactionCreated",
    "Payload": {
        "id": "transaction-uuid",
        "account_id_from": "account-uuid-from",
        "account_id_to": "account-uuid-to",
        "amount": 100.50
    }
}
```

### BalanceUpdated

Emitido quando o saldo de uma conta é atualizado.

```json
{
    "Name": "BalanceUpdated",
    "Payload": {
        "account_id_from": "account-uuid-from",
        "account_id_to": "account-uuid-"
        "balance_account_from": 899.90
        "balance_account_to": 100.50
    }
}
```

## 📁 Estrutura do Projeto

```
.
├── docker-compose.yaml          # Orquestração de containers
├── client.http                  # Exemplos de requisições HTTP
│
├── walletCore/                  # Microsserviço principal (Go)
│   ├── cmd/
│   │   └── walletcore/
│   │       └── main.go         # Ponto de entrada
│   ├── internal/
│   │   ├── entity/             # Entidades de domínio
│   │   ├── event/              # Eventos de domínio
│   │   ├── usecase/            # Casos de uso
│   │   ├── database/           # Repositories
│   │   ├── web/                # Handlers HTTP
│   │   └── gateway/            # Interfaces de repositórios
│   └── pkg/
│       ├── events/             # Event Dispatcher
│       ├── kafka/              # Cliente Kafka
│       └── uow/                # Unit of Work
│
└── balanceService/              # Microsserviço de saldos (Python)
    ├── app.py                  # Aplicação Flask
    ├── listen_consumer.py      # Consumer Kafka
    ├── controller/             # Controllers
    ├── usecase/                # Casos de uso
    ├── dao/                    # Data Access Objects
    ├── dto/                    # Data Transfer Objects
    └── pkg/
        ├── kafka/              # Cliente Kafka
        └── postgresql/         # Conexão PostgreSQL
```

## 🧪 Testes

### Wallet Core

```bash
cd walletCore
go test ./...
```

## 🛑 Parar os Serviços

```bash
docker compose down
```

Para remover também os volumes (dados):

```bash
docker compose down -v
```

## 📚 Conceitos Aplicados

- **Event Driven Architecture (EDA)**
- **Clean Architecture**
- **Domain Driven Design (DDD)**
- **CQRS (Command Query Responsibility Segregation)**
- **Event Sourcing**
- **Unit of Work Pattern**
- **Repository Pattern**
- **Dependency Injection**

## 🎓 Sobre o Full Cycle

Este projeto faz parte do curso [Full Cycle](https://fullcycle.com.br/), uma formação completa para desenvolvedores que desejam dominar arquitetura de software, microsserviços, e as melhores práticas de desenvolvimento.

## 👨‍💻 Autor

**Leomara** - [@LeomaraAC](https://github.com/LeomaraAC)

## 📝 Licença

Este projeto foi desenvolvido para fins educacionais como parte do desafio do curso Full Cycle.

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no repositório!
