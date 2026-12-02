# Sistema de Delivery Local - Banco de Dados

Turma: 4º Período de Sistemas de Informação  
Equipe: Marcus Vinicius de Sousa Reis, Rafael Mendes da Paz, Ricardo Henrique dos Santos, Ronaldo da Silva Lima e Ytalo Emanuel Sanches Mondego

## Passo a passo completo - Comandos da Integração

### 1. Criar o banco no MySQL Workbench

No MySQL Workbench: File > Open SQL Script > Abrir db_delivery_01.sql > Clicar no raio para rodar. Isso cria o banco db_delivery_local.

obs: execute o script uma única vez para criar o banco. Não execute novamente se o banco já existir, pois o script não apaga nem recria o banco.

### 2. Abrir o projeto no VS Code

Abra o VS Code e selecione Arquivo > Abrir Pasta. Escolha a pasta integracao-backend-python.

obs: essa pasta contém os arquivos app_integracao.py e requirements.txt, necessários para executar a integração.

### 3. Instalar dependências (no terminal do VS Code)

No terminal do VS Code, entre na pasta que contém o arquivo requirements.txt e execute:

pip install -r requirements.txt

Conteúdo do requirements.txt:

flask
mysql-connector-python

### 4. Configuração da conexão no app_integracao.py

def conectar():
    return mysql.connector.connect(host='localhost', user='root', password='SUA_SENHA', database='db_delivery_local')

IMPORTANTE: substitua SUA_SENHA pela senha do usuário root do MySQL instalado na máquina de quem estiver executando o projeto. Cada pessoa deverá utilizar sua própria senha.

### 5. Rodar a integração no terminal do VS Code

Na pasta que contém o arquivo app_integracao.py, execute:

python app_integracao.py

Tem que aparecer: Running on http://127.0.0.1:5000

IMPORTANTE: Deixa o terminal aberto rodando. Se fechar o VS Code, o site cai e aparece ERR_CONNECTION_REFUSED.

## Como entrar nos links - LEIA ISSO ANTES DE TESTAR

Os links só funcionam se o servidor estiver rodando. Não adianta abrir o link com o VS Code fechado.

Passo 1: Abre o VS Code e abre o terminal (Ctrl + aspas)

Passo 2: Certifique-se de que o terminal está na pasta que contém o arquivo app_integracao.py.

Passo 3: Execute: python app_integracao.py

Passo 4: Espera aparecer: Running on http://127.0.0.1:5000

Passo 5: DEIXA O TERMINAL ABERTO. Não fecha o VS Code.

Passo 6: Agora sim abre o Chrome e cola o link.

Passo 7: Se aparecer ERR_CONNECTION_REFUSED ou "Não é possível aceder a este site", é porque o servidor parou. Volta no VS Code, roda python app_integracao.py de novo e aperta F5 no navegador.

Para parar o servidor no final, aperta Ctrl + C no terminal do VS Code.

## Links para testar (com o servidor rodando)

http://127.0.0.1:5000/

http://127.0.0.1:5000/pedidos

http://127.0.0.1:5000/produtos

http://127.0.0.1:5000/pedidos/cliente/1

http://127.0.0.1:5000/pedidos/1/total

http://127.0.0.1:5000/historico

http://127.0.0.1:5000/relatorio/mais-vendidos

Resultado do teste principal:

{"status": "Integracao OK", "msg": "Python conectado no db_delivery_local!"}

## Testar PUT e POST (Trigger e Transação)

PUT - Atualizar o status de um pedido (o trigger grava em Historico_Pedidos, veja em /historico). O novo status precisa ser diferente do atual, senão o trigger não grava nada. Status válidos: Preparando, Saiu para entrega, Entregue e Cancelado. Pedido Entregue ou Cancelado não pode mudar de status.

Opção 1 - curl.exe (Windows PowerShell):

curl.exe -X PUT "http://127.0.0.1:5000/pedidos/3/status" -H "Content-Type: application/json" -d '{\"status\":\"Entregue\"}'

Opção 2 - Invoke-RestMethod (Windows PowerShell):

Invoke-RestMethod -Uri "http://127.0.0.1:5000/pedidos/4/status" -Method PUT -ContentType "application/json" -Body '{"status":"Saiu para entrega"}'

POST - Cadastrar um pedido (transação com COMMIT / ROLLBACK):

Opção 1 - curl.exe (Windows PowerShell):

curl.exe -X POST "http://127.0.0.1:5000/pedidos" -H "Content-Type: application/json" -d '{\"id_cliente\":1,\"id_restaurante\":1,\"itens\":[{\"id_produto\":1,\"quantidade\":2}]}'

Opção 2 - Invoke-RestMethod (Windows PowerShell):

Invoke-RestMethod -Uri "http://127.0.0.1:5000/pedidos" -Method POST -ContentType "application/json" -Body '{"id_cliente":1,"id_restaurante":1,"itens":[{"id_produto":1,"quantidade":2}]}'

obs: utilize apenas uma das opções para cada operação. As duas executam a mesma ação, portanto não é necessário executar ambas. A opção 2 pode ser utilizada como alternativa caso a opção 1 apresente erro ou se preferir utilizar o Invoke-RestMethod. Esses comandos devem ser executados com o servidor rodando e alteram os dados do banco. Para repetir o teste PUT, utilize um pedido que ainda não esteja Entregue ou Cancelado e ajuste o ID e o status conforme necessário.

## O que a integração usa do banco

VIEW vw_pedidos_completos - Rota /pedidos

VIEW vw_produtos_restaurantes - Rota /produtos

PROCEDURE consultar_pedidos_cliente - Rota /pedidos/cliente/1

FUNCTION calcular_total_pedido e calcular_total_com_entrega - Rota /pedidos/1/total

TRIGGER trg_historico_pedidos - Rota PUT /pedidos/3/status

TRIGGER trg_pedidos_validar_status - Rota PUT /pedidos/3/status (bloqueia mudar o status de pedido Entregue ou Cancelado)

TRIGGER trg_itens_validar_restaurante - Rota POST /pedidos (bloqueia produto de outro restaurante)

Transação com COMMIT / ROLLBACK - Rota POST /pedidos

JOIN produtos mais vendidos - Rota /relatorio/mais-vendidos

## Arquivos do projeto

- db_delivery_01.sql - banco de dados db_delivery_local (tabelas, restrições, consultas, índices, views, trigger, procedure, function e transações)
- integracao-backend-python/app_integracao.py - backend em Python (Flask) conectado ao MySQL
- integracao-backend-python/requirements.txt - dependências do backend
- README.md - este arquivo