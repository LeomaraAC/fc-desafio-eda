from exception.not_found_exception import NotFoundException
from dao.balance_dao import BalanceDao
from dto.output_get_balance_dto import OutputGetBalanceDto

class GetBalanceUsecase:
    @staticmethod
    def execute(account_id: str):
        """
        Executa o caso de uso de buscar saldo
        
        Args:
            account_id (str): ID da conta
            
        Returns:
            OutputGetBalanceDto: DTO com os dados do saldo
        """
        balance_data = BalanceDao.find_by_account_id(account_id)
        if not balance_data:
            raise NotFoundException(f"Conta com ID {account_id} não encontrada.")
        return OutputGetBalanceDto(
            account_id=balance_data['account_id'],
            balance=balance_data['balance']
        )
