-- ================================================================
-- PROJETO: SISTEMA DE DELIVERY LOCAL - db_delivery_local
-- Equipe: Marcus Vinicius de Sousa Reis, Rafael Mendes da Paz, Ricardo Henrique dos Santos, Ronaldo da Silva Lima e Ytalo Emanuel Sanches Mondego
-- ================================================================
-- ITEM 0: CRIACAO DO BANCO
-- ================================================================

-- Requisito: MySQL 8.0.16 ou superior (a partir dessa versao o CHECK e aplicado).
-- Execute este script uma unica vez para criar o banco db_delivery_local.

CREATE DATABASE db_delivery_local;

USE db_delivery_local;
-- ================================================================
-- ITEM 1: CRIACAO DAS TABELAS
-- Politica das chaves estrangeiras:
-- RESTRICT -> nao deixa apagar quem tem historico (cliente, restaurante, produto)
-- CASCADE  -> apaga os dependentes que nao fazem sentido sozinhos
-- (itens de um pedido, historico de um pedido)
-- ================================================================

CREATE TABLE Clientes  (
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    bairro VARCHAR(50),
    endereco TEXT
) ENGINE=InnoDB;

CREATE TABLE Restaurantes (
    id_restaurante INT AUTO_INCREMENT PRIMARY KEY,
    nome_restaurante VARCHAR(100) NOT NULL,
    tipo_comida VARCHAR(50),
    taxa_entrega DECIMAL(5,2) NOT NULL DEFAULT 0.00
) ENGINE=InnoDB;

CREATE TABLE Produtos (
    id_produto INT AUTO_INCREMENT PRIMARY KEY,
    nome_produto VARCHAR(100) NOT NULL,
    preco DECIMAL(6,2) NOT NULL,
    id_restaurante INT NOT NULL,
    CONSTRAINT fk_produtos_restaurantes
        FOREIGN KEY (id_restaurante)
        REFERENCES Restaurantes(id_restaurante)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
) ENGINE=InnoDB;

CREATE TABLE Pedidos (
    id_pedido INT AUTO_INCREMENT PRIMARY KEY,
    id_cliente INT NOT NULL,
    id_restaurante INT NOT NULL,
    data_pedido DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) NOT NULL DEFAULT 'Preparando',
    CONSTRAINT fk_pedidos_clientes
        FOREIGN KEY (id_cliente)
        REFERENCES Clientes(id_cliente)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    CONSTRAINT fk_pedidos_restaurantes
        FOREIGN KEY (id_restaurante)
        REFERENCES Restaurantes(id_restaurante)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
) ENGINE=InnoDB;

CREATE TABLE Itens_Pedido (
    id_item INT AUTO_INCREMENT PRIMARY KEY,
    id_pedido INT NOT NULL,
    id_produto INT NOT NULL,
    quantidade INT NOT NULL,
    CONSTRAINT fk_itens_pedidos
        FOREIGN KEY (id_pedido)
        REFERENCES Pedidos(id_pedido)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    CONSTRAINT fk_itens_produtos
        FOREIGN KEY (id_produto)
        REFERENCES Produtos(id_produto)
        ON DELETE RESTRICT
        ON UPDATE CASCADE
) ENGINE=InnoDB;

-- ================================================================
-- ITEM 2: RESTRICOES DE INTEGRIDADE
-- ================================================================

-- UNIQUE: nao permite dois clientes com o mesmo telefone
ALTER TABLE Clientes
    ADD CONSTRAINT uq_clientes_telefone UNIQUE (telefone);

-- CHECK: valida os valores aceitos em cada coluna
ALTER TABLE Produtos
    ADD CONSTRAINT chk_produtos_preco CHECK (preco > 0);

ALTER TABLE Restaurantes
    ADD CONSTRAINT chk_restaurantes_taxa CHECK (taxa_entrega >= 0);

ALTER TABLE Itens_Pedido
    ADD CONSTRAINT chk_itens_quantidade CHECK (quantidade > 0);

ALTER TABLE Pedidos
    ADD CONSTRAINT chk_pedidos_status
    CHECK (status IN (
        'Preparando',
        'Saiu para entrega',
        'Entregue',
        'Cancelado'
    ));

-- ================================================================
-- ITEM 3: POVOAMENTO
-- ================================================================

INSERT INTO Clientes (nome, telefone, bairro, endereco) VALUES
('Marcus Vinicius', '(98) 98811-2233', 'Anjo da Guarda', 'Rua da Paz, 123'),
('Ricardo Henrique', '(98) 98844-5566', 'Maiobinha', 'Rua do Sol, 321'),
('Ytalo Emanuel', '(98) 98855-6677', 'Cohatrac', 'Av. Brasil, 654'),
('Ronaldo Lima', '(98) 98866-7788', 'Turu', 'Rua das Palmeiras, 87');

INSERT INTO Restaurantes (nome_restaurante, tipo_comida, taxa_entrega) VALUES
('Sabor Maranhense', 'Comida Típica', 5.00),
('Burguer São Luís', 'Lanches', 7.00),
('Açaí do Turu', 'Açaí e Sobremesas', 4.50);

INSERT INTO Produtos (nome_produto, preco, id_restaurante) VALUES
('Arroz de Cuxá com Peixe', 32.90, 1),
('Galinhada Maranhense', 28.50, 1),
('X-Salada Duplo', 22.00, 2),
('Batata Frita G', 18.00, 2),
('Açaí 500ml com Toppings', 19.90, 3);

INSERT INTO Pedidos (id_cliente, id_restaurante, status) VALUES
(1, 1, 'Entregue'),
(2, 1, 'Entregue'),
(3, 2, 'Preparando');

INSERT INTO Itens_Pedido (id_pedido, id_produto, quantidade) VALUES
(1, 1, 1),
(2, 2, 1),
(3, 3, 1),
(3, 4, 1);

-- ================================================================
-- ITEM 4: CONSULTAS INICIAIS COM JOIN
-- ================================================================

SELECT
    p.id_pedido,
    c.nome AS Cliente,
    r.nome_restaurante AS Restaurante,
    p.status
FROM Pedidos p
INNER JOIN Clientes c ON p.id_cliente = c.id_cliente
INNER JOIN Restaurantes r ON p.id_restaurante = r.id_restaurante;

SELECT
    cli.nome AS Cliente,
    rest.nome_restaurante AS Restaurante,
    prod.nome_produto AS Produto,
    ip.quantidade,
    prod.preco,
    (ip.quantidade * prod.preco) AS Total_Item
FROM Pedidos ped
JOIN Clientes cli ON ped.id_cliente = cli.id_cliente
JOIN Restaurantes rest ON ped.id_restaurante = rest.id_restaurante
JOIN Itens_Pedido ip ON ped.id_pedido = ip.id_pedido
JOIN Produtos prod ON ip.id_produto = prod.id_produto
ORDER BY ped.id_pedido;

-- ================================================================
-- ITEM 5: CONSULTAS AVANCADAS
-- ================================================================

-- 5.1 Produtos mais vendidos
SELECT
    prod.nome_produto,
    SUM(ip.quantidade) AS total_vendido
FROM Itens_Pedido ip
INNER JOIN Produtos prod ON ip.id_produto = prod.id_produto
GROUP BY prod.id_produto, prod.nome_produto
ORDER BY total_vendido DESC;

-- 5.2 Clientes que mais realizaram pedidos
SELECT
    c.nome,
    COUNT(p.id_pedido) AS total_pedidos
FROM Clientes c
INNER JOIN Pedidos p ON c.id_cliente = p.id_cliente
GROUP BY c.id_cliente, c.nome
ORDER BY total_pedidos DESC;

-- 5.3 Valor dos produtos por pedido (nao inclui taxa de entrega)
SELECT
    p.id_pedido,
    c.nome AS cliente,
    SUM(ip.quantidade * prod.preco) AS valor_produtos
FROM Pedidos p
INNER JOIN Clientes c ON p.id_cliente = c.id_cliente
INNER JOIN Itens_Pedido ip ON p.id_pedido = ip.id_pedido
INNER JOIN Produtos prod ON ip.id_produto = prod.id_produto
GROUP BY p.id_pedido, c.nome
ORDER BY p.id_pedido;

-- 5.4 Quantidade de pedidos por status
SELECT status, COUNT(*) AS quantidade_pedidos
FROM Pedidos
GROUP BY status;

-- 5.5 Clientes que ainda nao realizaram pedidos
SELECT c.id_cliente, c.nome
FROM Clientes c
LEFT JOIN Pedidos p ON p.id_cliente = c.id_cliente
WHERE p.id_pedido IS NULL;

-- 5.6 HAVING: restaurantes que receberam 2 ou mais pedidos
SELECT
    r.nome_restaurante,
    COUNT(p.id_pedido) AS total_pedidos
FROM Restaurantes r
INNER JOIN Pedidos p ON p.id_restaurante = r.id_restaurante
GROUP BY r.id_restaurante, r.nome_restaurante
HAVING COUNT(p.id_pedido) >= 2;

-- 5.7 Subconsulta: produtos com preco acima da media
SELECT nome_produto, preco
FROM Produtos
WHERE preco > (SELECT AVG(preco) FROM Produtos)
ORDER BY preco DESC;

-- ================================================================
-- ITEM 6: INDICES E ANALISE DE CONSULTA
-- ================================================================

-- O InnoDB ja cria indice automaticamente para toda chave estrangeira
-- (Pedidos.id_cliente, Pedidos.id_restaurante, Itens_Pedido.id_pedido,
-- Itens_Pedido.id_produto e Produtos.id_restaurante). Por isso o indice
-- criado aqui e em uma coluna SEM chave estrangeira: Pedidos.status.
CREATE INDEX idx_pedidos_status
    ON Pedidos(status);

-- Mostra os indices da tabela (os das chaves estrangeiras aparecem sozinhos).
SHOW INDEX FROM Pedidos;

-- EXPLAIN mostra o plano de execucao escolhido pelo MySQL.
-- Em tabelas muito pequenas (como esta, com poucas linhas) o MySQL pode preferir
-- ler a tabela inteira (type = ALL) mesmo existindo indice na coluna id_cliente.
-- Por isso a comparacao ANTES x DEPOIS logo abaixo usa uma tabela com 50.000 linhas.
EXPLAIN
SELECT *
FROM Pedidos
WHERE id_cliente = 1;

-- Comparacao ANTES x DEPOIS do indice.
-- As tabelas do projeto sao pequenas demais para mostrar diferenca, entao
-- usamos uma tabela de teste com 50.000 linhas (apagada no final).
CREATE TABLE Teste_Indice (
    id INT AUTO_INCREMENT PRIMARY KEY,
    status VARCHAR(20) NOT NULL,
    valor DECIMAL(8,2) NOT NULL
) ENGINE=InnoDB;

SET SESSION cte_max_recursion_depth = 50000;

INSERT INTO Teste_Indice (status, valor)
WITH RECURSIVE seq (n) AS (
    SELECT 1
    UNION ALL
    SELECT n + 1 FROM seq WHERE n < 50000
)
SELECT
    CASE
        WHEN n MOD 100 = 0 THEN 'Cancelado'
        WHEN n MOD 100 < 5 THEN 'Preparando'
        WHEN n MOD 100 < 10 THEN 'Saiu para entrega'
        ELSE 'Entregue'
    END,
    10 + (n MOD 90)
FROM seq;

-- ANTES do indice: type = ALL (le a tabela inteira), rows ~ 50000
EXPLAIN
SELECT * FROM Teste_Indice WHERE status = 'Cancelado';

CREATE INDEX idx_teste_status ON Teste_Indice(status);
ANALYZE TABLE Teste_Indice;

-- DEPOIS do indice: type = ref, key = idx_teste_status, rows ~ 500
EXPLAIN
SELECT * FROM Teste_Indice WHERE status = 'Cancelado';

DROP TABLE Teste_Indice;

-- ================================================================
-- ITEM 7: VIEWS
-- ================================================================

CREATE VIEW vw_pedidos_completos AS
SELECT
    p.id_pedido,
    c.nome AS cliente,
    r.nome_restaurante AS restaurante,
    p.data_pedido,
    p.status
FROM Pedidos p
INNER JOIN Clientes c ON p.id_cliente = c.id_cliente
INNER JOIN Restaurantes r ON p.id_restaurante = r.id_restaurante;

CREATE VIEW vw_produtos_restaurantes AS
SELECT
    prod.id_produto,
    prod.nome_produto,
    prod.preco,
    r.nome_restaurante,
    r.tipo_comida
FROM Produtos prod
INNER JOIN Restaurantes r ON prod.id_restaurante = r.id_restaurante;

-- Consultas de demonstracao das Views
SELECT * FROM vw_pedidos_completos;
SELECT * FROM vw_produtos_restaurantes;

-- ================================================================
-- ITEM 8: TABELA DE HISTORICO E TRIGGERS
-- 8.1 trg_historico_pedidos       : grava no historico quando o status muda
-- 8.2 trg_itens_validar_restaurante : o produto precisa ser do restaurante do pedido
-- 8.3 trg_pedidos_validar_status  : pedido Entregue ou Cancelado nao muda mais de status
-- ================================================================

CREATE TABLE Historico_Pedidos (
    id_historico INT AUTO_INCREMENT PRIMARY KEY,
    id_pedido INT NOT NULL,
    status_anterior VARCHAR(20),
    novo_status VARCHAR(20),
    data_alteracao DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_historico_pedido
        FOREIGN KEY (id_pedido)
        REFERENCES Pedidos(id_pedido)
        ON DELETE CASCADE
        ON UPDATE CASCADE
) ENGINE=InnoDB;

DELIMITER //

CREATE TRIGGER trg_historico_pedidos
AFTER UPDATE ON Pedidos
FOR EACH ROW
BEGIN
    IF NOT (OLD.status <=> NEW.status) THEN
        INSERT INTO Historico_Pedidos (
            id_pedido,
            status_anterior,
            novo_status
        )
        VALUES (
            OLD.id_pedido,
            OLD.status,
            NEW.status
        );
    END IF;
END //

CREATE TRIGGER trg_itens_validar_restaurante
BEFORE INSERT ON Itens_Pedido
FOR EACH ROW
BEGIN
    DECLARE v_rest_pedido INT;
    DECLARE v_rest_produto INT;

    SELECT id_restaurante INTO v_rest_pedido
    FROM Pedidos
    WHERE id_pedido = NEW.id_pedido;

    SELECT id_restaurante INTO v_rest_produto
    FROM Produtos
    WHERE id_produto = NEW.id_produto;

    -- Regra: o produto precisa ser do mesmo restaurante do pedido
    IF v_rest_pedido <> v_rest_produto THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Produto nao pertence ao restaurante do pedido';
    END IF;
END //

CREATE TRIGGER trg_pedidos_validar_status
BEFORE UPDATE ON Pedidos
FOR EACH ROW
BEGIN
    -- Regra: pedido Entregue ou Cancelado e final, nao pode mudar de status
    IF OLD.status IN ('Entregue', 'Cancelado') AND NEW.status <> OLD.status THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Pedido Entregue ou Cancelado nao pode mudar de status';
    END IF;
END //

DELIMITER ;

-- Teste do Trigger 8.1: altera o status do pedido 3.
-- O Trigger registra automaticamente a mudanca no historico.
UPDATE Pedidos
SET status = 'Saiu para entrega'
WHERE id_pedido = 3;

SELECT * FROM Historico_Pedidos;

-- O trigger 8.2 e testado no Item 11.3 (procedure registrar_pedido).
-- O trigger 8.3 pode ser testado pelo backend: PUT em um pedido que ja esta Entregue.

-- ================================================================
-- ITEM 9: STORED PROCEDURE
-- ================================================================

DELIMITER //

CREATE PROCEDURE consultar_pedidos_cliente(
    IN p_id_cliente INT
)
BEGIN
    SELECT
        p.id_pedido,
        c.nome AS cliente,
        r.nome_restaurante AS restaurante,
        p.data_pedido,
        p.status
    FROM Pedidos p
    INNER JOIN Clientes c ON p.id_cliente = c.id_cliente
    INNER JOIN Restaurantes r ON p.id_restaurante = r.id_restaurante
    WHERE p.id_cliente = p_id_cliente
    ORDER BY p.data_pedido DESC;
END //

DELIMITER ;

-- Teste da procedure
CALL consultar_pedidos_cliente(1);

-- A procedure registrar_pedido (com transacao e tratamento de erro) esta no Item 11.3.

-- ================================================================
-- ITEM 10: FUNCTION
-- ================================================================

DELIMITER //

CREATE FUNCTION calcular_total_pedido(
    p_id_pedido INT
)
RETURNS DECIMAL(10,2)
READS SQL DATA
BEGIN
    DECLARE v_total DECIMAL(10,2);

    SELECT COALESCE(SUM(ip.quantidade * prod.preco), 0.00)
    INTO v_total
    FROM Itens_Pedido ip
    INNER JOIN Produtos prod ON ip.id_produto = prod.id_produto
    WHERE ip.id_pedido = p_id_pedido;

    RETURN v_total;
END //

-- Total do pedido incluindo a taxa de entrega do restaurante
CREATE FUNCTION calcular_total_com_entrega(
    p_id_pedido INT
)
RETURNS DECIMAL(10,2)
READS SQL DATA
BEGIN
    DECLARE v_produtos DECIMAL(10,2);
    DECLARE v_taxa DECIMAL(5,2);

    SET v_produtos = calcular_total_pedido(p_id_pedido);

    SELECT r.taxa_entrega
    INTO v_taxa
    FROM Pedidos p
    INNER JOIN Restaurantes r ON p.id_restaurante = r.id_restaurante
    WHERE p.id_pedido = p_id_pedido;

    RETURN v_produtos + COALESCE(v_taxa, 0.00);
END //

DELIMITER ;

-- Teste das functions
SELECT
    id_pedido,
    calcular_total_pedido(id_pedido) AS valor_total_produtos,
    calcular_total_com_entrega(id_pedido) AS valor_com_entrega
FROM Pedidos
ORDER BY id_pedido;

-- ================================================================
-- ITEM 11: TRANSACOES
-- ================================================================

-- 11.1 Exemplo de transacao confirmada (COMMIT).
-- Registra um novo pedido e seus itens na mesma transacao.

START TRANSACTION;

INSERT INTO Pedidos (id_cliente, id_restaurante, status)
VALUES (1, 1, 'Preparando');

SET @novo_pedido = LAST_INSERT_ID();

INSERT INTO Itens_Pedido (id_pedido, id_produto, quantidade)
VALUES
(@novo_pedido, 1, 1),
(@novo_pedido, 2, 1);

COMMIT;

-- Conferir o pedido criado
SELECT *
FROM Pedidos
WHERE id_pedido = @novo_pedido;

SELECT *
FROM Itens_Pedido
WHERE id_pedido = @novo_pedido;

-- Total esperado: 61.40 (sem entrega) e 66.40 (com a taxa de 5.00 do restaurante 1)
SELECT calcular_total_pedido(@novo_pedido) AS total_produtos,
       calcular_total_com_entrega(@novo_pedido) AS total_com_entrega;

-- 11.2 Exemplo de transacao desfeita (ROLLBACK).
-- A insercao abaixo e valida, mas sera desfeita pelo ROLLBACK.

START TRANSACTION;

INSERT INTO Pedidos (id_cliente, id_restaurante, status)
VALUES (2, 1, 'Preparando');

SET @pedido_cancelado_teste = LAST_INSERT_ID();

ROLLBACK;

-- O SELECT abaixo nao deve retornar o pedido desfeito.
SELECT *
FROM Pedidos
WHERE id_pedido = @pedido_cancelado_teste;

-- 11.3 Transacao dentro de uma PROCEDURE, com tratamento de erro.
-- Se qualquer comando falhar (CHECK, trigger, FK...), o handler faz ROLLBACK
-- e devolve a mensagem de erro, sem derrubar o script.

DELIMITER //

CREATE PROCEDURE registrar_pedido(
    IN  p_id_cliente INT,
    IN  p_id_restaurante INT,
    IN  p_id_produto INT,
    IN  p_quantidade INT,
    OUT p_id_pedido INT,
    OUT p_msg VARCHAR(255)
)
BEGIN
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        GET DIAGNOSTICS CONDITION 1 p_msg = MESSAGE_TEXT;
        ROLLBACK;
        SET p_id_pedido = NULL;
        SET p_msg = CONCAT('ROLLBACK executado: ', p_msg);
    END;

    START TRANSACTION;

    INSERT INTO Pedidos (id_cliente, id_restaurante)
    VALUES (p_id_cliente, p_id_restaurante);

    SET p_id_pedido = LAST_INSERT_ID();

    INSERT INTO Itens_Pedido (id_pedido, id_produto, quantidade)
    VALUES (p_id_pedido, p_id_produto, p_quantidade);

    COMMIT;

    SET p_msg = 'Pedido registrado com COMMIT';
END //

DELIMITER ;

-- Teste 1 - valido: termina em COMMIT
CALL registrar_pedido(2, 3, 5, 1, @id1, @msg1);
SELECT @id1 AS id_pedido, @msg1 AS mensagem;

-- Teste 2 - quantidade 0 viola o CHECK chk_itens_quantidade: termina em ROLLBACK
CALL registrar_pedido(2, 3, 5, 0, @id2, @msg2);
SELECT @id2 AS id_pedido, @msg2 AS mensagem;

-- Teste 3 - produto 3 e do restaurante 2, mas o pedido e do restaurante 1:
-- o trigger 8.2 bloqueia e a procedure faz ROLLBACK
CALL registrar_pedido(2, 1, 3, 1, @id3, @msg3);
SELECT @id3 AS id_pedido, @msg3 AS mensagem;

-- Prova de que os ROLLBACKs funcionaram: nenhum pedido ficou sem itens (esperado: 0)
SELECT COUNT(*) AS pedidos_sem_itens
FROM Pedidos p
LEFT JOIN Itens_Pedido ip ON ip.id_pedido = p.id_pedido
WHERE ip.id_item IS NULL;

-- ================================================================
-- FIM DO SCRIPT
-- ================================================================
