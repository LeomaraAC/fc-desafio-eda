
from dataclasses import dataclass


@dataclass
class OutputGetBalanceDto:
    account_id: str
    balance: float