from dao.balance_dao import BalanceDao
from dto.input_save_balance_updated_dto import InputSaveBalanceUpdatedDto

class SaveBalanceUsecase:
    @staticmethod
    def execute(message: dict):
        """
        Executa o caso de uso de salvar saldo
        
        Args:
            input_dto (InputSaveBalanceUpdatedDto): DTO com os dados do saldo
        """
        payload = message["Payload"]
        input_dto_from = InputSaveBalanceUpdatedDto(account_id=payload['account_id_from'], balance=payload['balance_account_from'])
        BalanceDao.save(input_dto_from)
        if input_dto_from.account_id == payload['account_id_to']:
            return
        input_dto_to = InputSaveBalanceUpdatedDto(account_id=payload['account_id_to'], balance=payload['balance_account_to'])
        BalanceDao.save(input_dto_to)
