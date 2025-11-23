CREATE TABLE
    IF NOT EXISTS clients (
        id VARCHAR(255) PRIMARY KEY,
        name VARCHAR(255),
        email VARCHAR(255),
        created_at date
    );

CREATE TABLE
    IF NOT EXISTS accounts (
        id VARCHAR(255) PRIMARY KEY,
        client_id VARCHAR(255),
        balance float,
        created_at date
    );

CREATE TABLE
    IF NOT EXISTS transactions (
        id VARCHAR(255) PRIMARY KEY,
        account_id_from VARCHAR(255),
        account_id_to VARCHAR(255),
        amount float,
        created_at date
    );

INSERT INTO clients (id, name, email, created_at) VALUES ('518484cb-8f28-4ad7-8c3d-1830170d6696', 'John Doe', 'john@doe.com', '2024-12-05'), ('648ab63a-666f-4540-b533-3c5af03d1fba', 'Jane Doe', 'jane@doe.com', '2024-12-05');

INSERT INTO accounts (id,client_id,balance,created_at) VALUES ('0e93dd79-fb05-4582-8c91-e70cb7c56516','518484cb-8f28-4ad7-8c3d-1830170d6696',100,'2024-12-05'), ('9c8bcb14-fdec-48ea-9b37-490aaf3a8b45','648ab63a-666f-4540-b533-3c5af03d1fba',50,'2024-12-05');

-- INSERT INTO transactions (id,account_id_from,account_id_to,amount,created_at) VALUES ('16ace9b7-fb69-4197-98f4-da2be2f9f817','0e93dd79-fb05-4582-8c91-e70cb7c56516','9c8bcb14-fdec-48ea-9b37-490aaf3a8b45',50.0,'2024-12-05');
