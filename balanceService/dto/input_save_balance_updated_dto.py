from dataclasses import dataclass


@dataclass
class InputSaveBalanceUpdatedDto:
    """DTO para receber dados de atualização de saldo"""
    account_id: str
    balance: float