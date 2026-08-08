import pytest
from backend.app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_get_produtos(client):
    resposta = client.get('/api/produtos')
    assert resposta.status_code == 200
    dados = resposta.get_json()
    assert dados['status'] == 'sucesso'
    assert len(dados['produtos']) > 0

def test_criar_pedido_sucesso(client):
    payload = {"cliente_nome": "Cliente Teste", "total": 23.40}
    resposta = client.post('/api/pedidos', json=payload)
    assert resposta.status_code == 201
    dados = resposta.get_json()
    assert dados['status'] == 'sucesso'

def test_criar_pedido_tratamento_erro(client):
    payload = {"cliente_nome": "Cliente Incompleto"}
    resposta = client.post('/api/pedidos', json=payload)
    assert resposta.status_code == 400
    dados = resposta.get_json()
    assert dados['status'] == 'erro'
