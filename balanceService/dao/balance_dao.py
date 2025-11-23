from dto.input_save_balance_updated_dto import InputSaveBalanceUpdatedDto
from pkg.postgresql.database import Database

class BalanceDao:
    @staticmethod
    def find_by_account_id(account_id):
        """
        Busca o saldo de uma conta pelo ID
        
        Args:
            account_id (str): ID da conta
            
        Returns:
            dict: Dados do saldo (account_id, balance)
            
        Raises:
            NotFoundException: Quando a conta não é encontrada
        """
        query = "SELECT account_id, balance FROM balance WHERE account_id = %s"
        return Database().get_one(sql=query, params=[account_id])

    @staticmethod
    def save(input: InputSaveBalanceUpdatedDto):
        """
        Salva ou atualiza o saldo de uma conta
        
        Args:
            account_id (str): ID da conta
            balance (float): Saldo da conta
        """
        
        query = """
            INSERT INTO balance (account_id, balance)
            VALUES (%s, %s)
            ON CONFLICT (account_id)
            DO UPDATE SET balance = EXCLUDED.balance
        """
        Database().save(sql=query, params=[input.account_id, input.balance])
    
