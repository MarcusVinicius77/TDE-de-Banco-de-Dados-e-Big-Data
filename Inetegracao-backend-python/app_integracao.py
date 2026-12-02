# ============================================================
# INTEGRACAO - BACKEND PYTHON + MYSQL
# Turma: 4 Periodo de Sistema de Informacao
# Equipe: Marcus Vinicius de Sousa Reis, Rafael Mendes da Paz, Ricardo Henrique dos Santos, Ronaldo da Silva Lima e Ytalo Emanuel Sanches Mondego
# Banco base: db_delivery_01.sql - db_delivery_local
# Como rodar: ver README (pip install -r requirements.txt e python app_integracao.py)
# ============================================================
from flask import Flask, jsonify, request
import mysql.connector

app = Flask(__name__)

STATUS_VALIDOS = ['Preparando', 'Saiu para entrega', 'Entregue', 'Cancelado']

# Trocar SUA_SENHA pela senha do root do MySQL da sua maquina (README, passo 4)
def conectar():
    return mysql.connector.connect(host='localhost', user='root', password='SUA_SENHA', database='db_delivery_local')

@app.route('/')
def home():
    try:
        db = conectar(); db.close()
        return jsonify({'status': 'Integracao OK', 'msg': 'Python conectado no db_delivery_local!'})
    except Exception as e:
        return jsonify({'status': 'Erro', 'erro': str(e)}), 500

# VIEW vw_pedidos_completos
@app.route('/pedidos')
def listar_pedidos():
    db = conectar(); cursor = db.cursor(dictionary=True)
    cursor.execute('SELECT * FROM vw_pedidos_completos')
    dados = cursor.fetchall(); cursor.close(); db.close()
    return jsonify(dados)

# VIEW vw_produtos_restaurantes
@app.route('/produtos')
def listar_produtos():
    db = conectar(); cursor = db.cursor(dictionary=True)
    cursor.execute('SELECT * FROM vw_produtos_restaurantes')
    dados = cursor.fetchall(); cursor.close(); db.close()
    return jsonify(dados)

# PROCEDURE consultar_pedidos_cliente
@app.route('/pedidos/cliente/<int:id_cliente>')
def pedidos_do_cliente(id_cliente):
    db = conectar(); cursor = db.cursor(dictionary=True)
    cursor.callproc('consultar_pedidos_cliente', [id_cliente])
    dados = []
    for result in cursor.stored_results():
        dados = result.fetchall()
    cursor.close(); db.close()
    return jsonify(dados)

# FUNCTION calcular_total_pedido e calcular_total_com_entrega
@app.route('/pedidos/<int:id_pedido>/total')
def total_pedido(id_pedido):
    db = conectar(); cursor = db.cursor(dictionary=True)
    cursor.execute('SELECT calcular_total_pedido(%s) AS total_produtos, calcular_total_com_entrega(%s) AS total_com_entrega', (id_pedido, id_pedido))
    total = cursor.fetchone(); cursor.close(); db.close()
    return jsonify({'id_pedido': id_pedido, 'total_produtos': float(total['total_produtos']), 'total_com_entrega': float(total['total_com_entrega'])})

# TRIGGER trg_historico_pedidos - quando muda status, trigger grava em Historico_Pedidos
# O trigger trg_pedidos_validar_status bloqueia mudar o status de pedido Entregue ou Cancelado
# Valida o status e se o pedido existe antes de atualizar
# Testar com o curl PUT do README
@app.route('/pedidos/<int:id_pedido>/status', methods=['PUT'])
def atualizar_status(id_pedido):
    dados = request.get_json(silent=True) or {}
    novo_status = dados.get('status')
    if novo_status not in STATUS_VALIDOS:
        return jsonify({'msg': 'Status invalido', 'status_validos': STATUS_VALIDOS}), 400
    db = conectar(); cursor = db.cursor(dictionary=True)
    try:
        cursor.execute('SELECT status FROM Pedidos WHERE id_pedido = %s', (id_pedido,))
        atual = cursor.fetchone()
        if atual is None:
            return jsonify({'msg': f'Pedido {id_pedido} nao encontrado'}), 404
        cursor.execute('UPDATE Pedidos SET status = %s WHERE id_pedido = %s', (novo_status, id_pedido))
        db.commit()
    except Exception as e:
        db.rollback()
        return jsonify({'msg': 'Erro ao atualizar o status', 'erro': str(e)}), 400
    finally:
        cursor.close(); db.close()
    if atual['status'] == novo_status:
        return jsonify({'msg': f'O pedido ja estava com o status {novo_status}. Nada mudou, o trigger nao gravou no historico.'})
    return jsonify({'msg': f'Status atualizado de {atual["status"]} para {novo_status}. Trigger gravou no historico!'})

@app.route('/historico')
def ver_historico():
    db = conectar(); cursor = db.cursor(dictionary=True)
    cursor.execute('SELECT * FROM Historico_Pedidos ORDER BY data_alteracao DESC')
    dados = cursor.fetchall(); cursor.close(); db.close()
    return jsonify(dados)

# TRANSACAO com COMMIT / ROLLBACK via Python - igual Item 11 do script SQL
# O trigger trg_itens_validar_restaurante bloqueia produto de outro restaurante (e a transacao faz ROLLBACK)
# Valida os dados recebidos antes de abrir a transacao
# Testar com o curl POST do README
@app.route('/pedidos', methods=['POST'])
def criar_pedido_com_transacao():
    dados = request.get_json(silent=True) or {}
    itens = dados.get('itens')
    if 'id_cliente' not in dados or 'id_restaurante' not in dados or not isinstance(itens, list) or not itens:
        return jsonify({'msg': 'Dados invalidos. Envie id_cliente, id_restaurante e uma lista itens com id_produto e quantidade'}), 400
    for item in itens:
        if not isinstance(item, dict) or 'id_produto' not in item or 'quantidade' not in item:
            return jsonify({'msg': 'Cada item precisa de id_produto e quantidade'}), 400
    db = None
    cursor = None
    try:
        db = conectar()
        cursor = db.cursor()
        db.start_transaction()
        cursor.execute('INSERT INTO Pedidos (id_cliente, id_restaurante, status) VALUES (%s, %s, %s)', (dados['id_cliente'], dados['id_restaurante'], 'Preparando'))
        id_novo = cursor.lastrowid
        for item in itens:
            cursor.execute('INSERT INTO Itens_Pedido (id_pedido, id_produto, quantidade) VALUES (%s, %s, %s)', (id_novo, item['id_produto'], item['quantidade']))
        db.commit()
        cursor.close(); db.close()
        return jsonify({'msg': 'Pedido criado com COMMIT', 'id_pedido': id_novo})
    except Exception as e:
        if db is not None:
            db.rollback()
            if cursor is not None:
                cursor.close()
            db.close()
        return jsonify({'msg': 'Erro, ROLLBACK executado', 'erro': str(e)}), 400

# Consulta avancada Item 5.1 do script SQL - produtos mais vendidos
@app.route('/relatorio/mais-vendidos')
def mais_vendidos():
    db = conectar(); cursor = db.cursor(dictionary=True)
    cursor.execute('SELECT prod.nome_produto, SUM(ip.quantidade) AS total_vendido FROM Itens_Pedido ip INNER JOIN Produtos prod ON ip.id_produto = prod.id_produto GROUP BY prod.id_produto, prod.nome_produto ORDER BY total_vendido DESC')
    dados = cursor.fetchall(); cursor.close(); db.close()
    return jsonify(dados)

if __name__ == '__main__':
    app.run(debug=True, port=5000)