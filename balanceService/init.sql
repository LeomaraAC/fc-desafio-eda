CREATE TABLE IF NOT EXISTS balance (
    account_id VARCHAR(255) PRIMARY KEY,
    balance DECIMAL(10, 2) NOT NULL DEFAULT 0
);

INSERT INTO balance (account_id, balance) VALUES ('0e93dd79-fb05-4582-8c91-e70cb7c56516', 100.00), ('9c8bcb14-fdec-48ea-9b37-490aaf3a8b45', 50.00);
