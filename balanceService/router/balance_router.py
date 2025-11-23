from exception.not_found_exception import NotFoundException
from flask import Blueprint
from controller.balance_controller import BalanceController

# Cria o blueprint para as rotas de balance
balance_bp = Blueprint('balance', __name__)


@balance_bp.route('/balance/<account_id>', methods=['GET'])
def get_balance(account_id):
    """
    Endpoint para buscar o saldo de uma conta
    
    Args:
        account_id (str): ID da conta
        
    Returns:
        Response: JSON com o saldo da conta
    """
    try:
        balance = BalanceController.get_balance(account_id)
        return {'balance': balance}, 200
    except NotFoundException as e:
        return {'error': str(e)}, 404
    except Exception as e:
        return {'error': str(e)}, 500
