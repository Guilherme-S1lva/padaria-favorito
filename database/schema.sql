-- Projeto Físico do Banco de Dados: Padaria Favorito
CREATE DATABASE padaria_favorito_db;

-- Tabela de Produtos
CREATE TABLE produtos (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    descricao TEXT,
    preco DECIMAL(10, 2) NOT NULL,
    categoria VARCHAR(50) NOT NULL,
    disponivel BOOLEAN DEFAULT TRUE
);

-- Tabela de Pedidos
CREATE TABLE pedidos (
    id SERIAL PRIMARY KEY,
    cliente_nome VARCHAR(100) NOT NULL,
    data_pedido TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(10, 2) NOT NULL,
    status VARCHAR(50) DEFAULT 'Pendente'
);

-- Registros Iniciais de Teste (Cardápio Completo)
INSERT INTO produtos (nome, descricao, preco, categoria, disponivel) VALUES
('Pão Francês (kg)', 'Crocante e assado de hora em hora.', 14.90, 'Paes', TRUE),
('Croissant Folhado', 'Massa folhada artesanal com manteiga pura.', 9.50, 'Paes', TRUE),
('Sanduíche Pernil da Casa', 'Pão francês, pernil artesanal, queijo derretido.', 24.00, 'Sanduiches', TRUE),
('Lanche Natural de Frango', 'Pão integral, frango desfiado e salada.', 18.50, 'Sanduiches', TRUE),
('Bolo de Cenoura com Vulcão', 'Fatia com cobertura cremosa de brigadeiro.', 9.50, 'Bolos', TRUE),
('Bolo Red Velvet', 'Massa aveludada com recheio de cream cheese.', 14.00, 'Bolos', TRUE),
('Torta Holandesa', 'Creme aveludado, biscoitos e ganache.', 13.50, 'Bolos', TRUE),
('Coxinha com Catupiry', 'Massa cremosa de batata com recheio temperado.', 7.50, 'Salgados', TRUE),
('Empada de Palmito', 'Massa podre tradicional que derrete na boca.', 8.00, 'Salgados', TRUE),
('Quiche de Alho Poró', 'Massa folhada com creme especial de queijos.', 11.00, 'Salgados', TRUE),
('Sonho de Creme', 'Massa fofinha com recheio de patissière.', 7.00, 'Doces', TRUE),
('Eclair de Chocolate', 'Bomba recheada com creme de chocolate nobre.', 9.00, 'Doces', TRUE),
('Café Espresso Duplo', 'Grãos 100% arábica moídos na hora.', 6.50, 'Bebidas', TRUE),
('Suco Natural de Laranja', 'Espremido na hora, sem adição de açúcar.', 10.00, 'Bebidas', TRUE);
