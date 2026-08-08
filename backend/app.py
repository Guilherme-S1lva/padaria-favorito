from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

produtos = [
    # Pães & Sanduíches
    {"id": 1, "nome": "Pão Francês (kg)", "descricao": "Crocante e assado de hora em hora.", "preco": 14.90, "categoria": "Paes", "disponivel": True},
    {"id": 2, "nome": "Croissant Folhado", "descricao": "Massa folhada artesanal com manteiga pura.", "preco": 9.50, "categoria": "Paes", "disponivel": True},
    {"id": 3, "nome": "Sanduíche Pernil da Casa", "descricao": "Pão francês, pernil artesanal, queijo derretido e vinagrete.", "preco": 24.00, "categoria": "Sanduiches", "disponivel": True},
    {"id": 4, "nome": "Lanche Natural de Frango", "descricao": "Pão integral, frango desfiado, cenoura, iogurte e salada.", "preco": 18.50, "categoria": "Sanduiches", "disponivel": True},

    # Bolos & Tortas
    {"id": 5, "nome": "Bolo de Cenoura com Vulcão", "descricao": "Fatia generosa com cobertura bem cremosa de brigadeiro.", "preco": 9.50, "categoria": "Bolos", "disponivel": True},
    {"id": 6, "nome": "Bolo Red Velvet", "descricao": "Massa aveludada com recheio leve de cream cheese.", "preco": 14.00, "categoria": "Bolos", "disponivel": True},
    {"id": 7, "nome": "Torta Holandesa", "descricao": "Creme aveludado, biscoitos de chocolate e ganache.", "preco": 13.50, "categoria": "Bolos", "disponivel": True},

    # Salgados
    {"id": 8, "nome": "Coxinha com Catupiry", "descricao": "Massa cremosa de batata com recheio bem temperado.", "preco": 7.50, "categoria": "Salgados", "disponivel": True},
    {"id": 9, "nome": "Empada de Palmito", "descricao": "Massa podre tradicional que derrete na boca.", "preco": 8.00, "categoria": "Salgados", "disponivel": True},
    {"id": 10, "nome": "Quiche de Alho Poró", "descricao": "Massa folhada leve com creme especial de queijos.", "preco": 11.00, "categoria": "Salgados", "disponivel": True},

    # Doces
    {"id": 11, "nome": "Sonho de Creme", "descricao": "Massa fofinha com recheio tradicional de patissière.", "preco": 7.00, "categoria": "Doces", "disponivel": True},
    {"id": 12, "nome": "Eclair de Chocolate", "descricao": "Bomba recheada com creme de chocolate nobre.", "preco": 9.00, "categoria": "Doces", "disponivel": True},

    # Bebidas
    {"id": 13, "nome": "Café Espresso Duplo", "descricao": "Grãos 100% arábica moídos na hora.", "preco": 6.50, "categoria": "Bebidas", "disponivel": True},
    {"id": 14, "nome": "Suco Natural de Laranja 500ml", "descricao": "Espremido na hora, sem adição de água ou açúcar.", "preco": 10.00, "categoria": "Bebidas", "disponivel": True}
]

pedidos = []

@app.route('/api/produtos', methods=['GET'])
def get_produtos():
    return jsonify({"status": "sucesso", "produtos": produtos}), 200

@app.route('/api/pedidos', methods=['POST'])
def criar_pedido():
    dados = request.get_json()
    if not dados or 'cliente_nome' not in dados or 'total' not in dados:
        return jsonify({"status": "erro", "mensagem": "Dados incompletos."}), 400
    
    novo_pedido = {
        "id": len(pedidos) + 1,
        "cliente_nome": dados['cliente_nome'],
        "total": float(dados['total']),
        "status": "Pendente"
    }
    pedidos.append(novo_pedido)
    return jsonify({"status": "sucesso", "mensagem": "Pedido registrado com sucesso!", "pedido": novo_pedido}), 201

if __name__ == '__main__':
    app.run(debug=True, port=5000)
