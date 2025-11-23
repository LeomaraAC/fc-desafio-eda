from flask import jsonify
from dao.balance_dao import BalanceDao
from usecase.get_balance_usecase import GetBalanceUsecase
from exception.not_found_exception import NotFoundException

class BalanceController:
    @staticmethod
    def get_balance(account_id):
        """
        Busca o saldo de uma conta
        
        Args:
            account_id (str): ID da conta
            
        Returns:
            Response: Resposta HTTP com o saldo ou erro
        """
        balance = GetBalanceUsecase.execute(account_id)
        return {'balance': balance.balance, 'account_id': balance.account_id}
