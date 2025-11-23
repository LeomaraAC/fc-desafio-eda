package create_account

import (
	"github.com.br/leomaraAC/fs-ms-wallet/internal/gateway"
	"github.com.br/leomaraAC/fs-ms-wallet/internal/entity"
	"github.com.br/leomaraAC/fs-ms-wallet/pkg/events"
)


type CreateAccountInputDTO struct {
	ClientID string `json:"client_id"`
}

type CreateAccountOutputDTO struct {
	ID string
}

type CreateAccountUseCase struct {
	AccountGateway gateway.AccountGateway
	ClientGateway gateway.ClientGateway
	EventDispatcher events.EventDispatcherInterface
	BalanceUpdated events.EventInterface
}

func NewCreateAccountUseCase(
	a gateway.AccountGateway, 
	c gateway.ClientGateway,
	eventDispatcher events.EventDispatcherInterface,
	balanceUpdated events.EventInterface,
) *CreateAccountUseCase {
	return &CreateAccountUseCase {
		AccountGateway: a,
		ClientGateway: c,
		EventDispatcher: eventDispatcher,
		BalanceUpdated: balanceUpdated,
	}
}

func (uc *CreateAccountUseCase) Execute(input CreateAccountInputDTO) (*CreateAccountOutputDTO, error) {
	client, err := uc.ClientGateway.Get(input.ClientID)
	if err != nil {
		return nil, err
	}

	account := entity.NewAccount(client)
	err = uc.AccountGateway.Save(account)
	if err != nil {
		return nil, err
	}

	// Disparar evento de balance atualizado
	balancePayload := map[string]interface{}{
		"account_id_from": account.ID,
		"account_id_to":   account.ID,
		"balance_account_from": account.Balance,
		"balance_account_to":   account.Balance,
	}
	uc.BalanceUpdated.SetPayload(balancePayload)
	uc.EventDispatcher.Dispatch(uc.BalanceUpdated)

	return &CreateAccountOutputDTO {
		ID: account.ID,
	}, nil
}

