@'
# 🥖 Padaria Favorito - Sistema de Gestão e Pedidos

Este repositório contém o código-fonte do **Projeto Integrador Transdisciplinar II**. O sistema consiste em uma aplicação web completa (Full-Stack) desenvolvida para gerenciar o cardápio e os pedidos da **Padaria Favorito**, oferecendo uma navegação dinâmica e responsiva.

---

## 🎯 Objetivo do Projeto
Aplicar conceitos práticos de Engenharia de Software, Interface Humano-Computador (IHC), Arquitetura MVC e Testes de Software para criar uma plataforma robusta e intuitiva para o ramo alimentício, com foco no público de São Paulo.

## 🏗️ Arquitetura e Padrões (MVC)
O projeto foi estruturado seguindo o padrão de projeto **MVC (Model-View-Controller)** para garantir a separação de responsabilidades:
*   **Model (Banco de Dados):** Modelagem relacional em PostgreSQL (`schema.sql`), estruturando as tabelas `produtos` e `pedidos`. O Back-end simula as interações com dicionários em memória durante o desenvolvimento.
*   **View (Front-end):** Interface do usuário em HTML5, CSS3 e JavaScript. O design foi projetado para ser responsivo e modular.
*   **Controller (Back-end):** API RESTful desenvolvida em **Python com Flask**, responsável por gerenciar as rotas HTTP, processar regras de negócio e tratar erros (Try/Except).

## 🎨 UI/UX e Identidade Visual
A interface foi projetada com base em fortes princípios de usabilidade e na experiência de grandes panificadoras corporativas:
*   **Design Unificado:** Optou-se por um **estilo visual ilustrativo e não realista** para a representação gráfica dos itens (utilizando vetores e emojis nativos). Essa decisão técnica evita a quebra visual na interface que fotografias realistas com fundos distintos causariam, mantendo a harmonia, a leveza da página e a padronização do catálogo.
*   **Navegação Dinâmica:** Implementação de abas (Tabs) para filtragem instantânea sem recarregar a página (SPA - Single Page Application behavior).
*   **Layout Corporativo:** Inclusão de seções institucionais (Kit Corporativo, Festas & Eventos) e rodapé com endereços físicos.

## ✅ Cobertura de Testes Unitários
A qualidade do software é garantida através da biblioteca **Pytest**, cobrindo o comportamento da API:
1.  `test_get_produtos`: Verifica se a rota de leitura do cardápio (`GET /api/produtos`) retorna o Status Code `200` e uma lista não vazia.
2.  `test_criar_pedido_sucesso`: Valida o envio de um payload correto para a rota de pedidos (`POST /api/pedidos`), exigindo o Status Code `201 (Created)`.
3.  `test_criar_pedido_tratamento_erro`: Testa a robustez da API ao enviar dados incompletos, confirmando se o sistema rejeita a ação e retorna o Status Code `400 (Bad Request)` com a devida mensagem de erro.

## 📁 Estrutura de Diretórios
```text
📦 projeto-integrador
 ┣ 📂 backend
 ┃ ┣ 📜 app.py           # Controller (API Flask)
 ┃ ┣ 📜 test_app.py      # Suíte de Testes (Pytest)
 ┃ ┗ 📜 __init__.py
 ┣ 📂 database
 ┃ ┗ 📜 schema.sql       # Script DDL do PostgreSQL
 ┣ 📂 frontend
 ┃ ┗ 📜 index.html       # View principal (Interface de Usuário)
 ┗ 📜 README.md          # Documentação do Projeto
Como Executar o Projeto Localmente
1. Pré-requisitos:

Python 3.10+

Navegador Web (Chrome, Edge, Firefox)

2. Instalação e Ativação do Ambiente:

Bash
# Criar e ativar a venv
python -m venv venv
# No Windows:
.\venv\Scripts\activate

# Instalar dependências
pip install flask flask-cors pytest
3. Executar o Servidor (Back-end):

Bash
python backend/app.py
A API estará disponível em http://127.0.0.1:5000

4. Acessar a Aplicação (Front-end):
Basta abrir o arquivo frontend/index.html em qualquer navegador web de sua preferência.

5. Rodar os Testes Unitários:

Bash
python -m pytest -v
Desenvolvido por: Guilherme Adriano da Silva

RGM: [Insira seu RGM Aqui]

Data: 02/04/26
'@ | Set-Content -Path README.md -Encoding utf8


Após salvar, execute os comandos do Git para enviar:

```powershell
git add .
git commit -m "docs: atualiza README com arquitetura e testes"