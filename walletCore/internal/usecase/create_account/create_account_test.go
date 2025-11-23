package create_account

import (
	"testing"
	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/mock"
	"github.com.br/leomaraAC/fs-ms-wallet/internal/entity"
	"github.com.br/leomaraAC/fs-ms-wallet/internal/usecase/mocks"
)

type ClientGatewayMock struct {
	mock.Mock
}

func (m *ClientGatewayMock) Save(client *entity.Client) error {
	args := m.Called(client)
	return args.Error(0)
}

func (m *ClientGatewayMock) Get(id string) (*entity.Client, error) {
	args := m.Called(id)
	return args.Get(0).(*entity.Client), args.Error(1)
}

type AccountGatewayMock struct {
	mock.Mock
}

func (m *AccountGatewayMock) Save(account *entity.Account) error {
	args := m.Called(account)
	return args.Error(0)
}

func (m *AccountGatewayMock) FindById(id string) (*entity.Account, error) {
	args := m.Called(id)
	return args.Get(0).(*entity.Account), args.Error(1)
}

func (m *AccountGatewayMock) UpdateBalance(account *entity.Account) error {
	args := m.Called(account)
	return args.Error(0)
}

// go test

func TestCreateAccountUseCase_Execute(t *testing.T) {
	client, _ := entity.NewClient("John Doe", "J@j")
	clientMock := &ClientGatewayMock{}
	clientMock.On("Get", client.ID).Return(client, nil)

	accountMock := &AccountGatewayMock {}
	accountMock.On("Save", mock.Anything).Return(nil)

	eventDispatcherMock := &mocks.EventDispatcherMock{}
	eventDispatcherMock.On("Dispatch", mock.Anything).Return(nil)

	balanceUpdatedEvent := &mocks.EventMock{}
	balanceUpdatedEvent.On("SetPayload", mock.Anything).Return()

	uc := NewCreateAccountUseCase(accountMock, clientMock, eventDispatcherMock, balanceUpdatedEvent)
	inputDto := CreateAccountInputDTO {
		ClientID: client.ID,
	}

	output, err := uc.Execute(inputDto)

	assert.Nil(t, err)
	assert.NotNil(t, output.ID)
	clientMock.AssertExpectations(t)
	accountMock.AssertExpectations(t)
	eventDispatcherMock.AssertExpectations(t)
	balanceUpdatedEvent.AssertExpectations(t)
	clientMock.AssertNumberOfCalls(t, "Get", 1)
	accountMock.AssertNumberOfCalls(t, "Save", 1)
	eventDispatcherMock.AssertNumberOfCalls(t, "Dispatch", 1)
	balanceUpdatedEvent.AssertNumberOfCalls(t, "SetPayload", 1)
}
